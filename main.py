import streamlit as st
from app.database import init_db, list_projects, get_project, save_project, delete_project, update_task
from modules.recipe_engine import generate_recipe, STARTER_RECIPES
from modules.storyboard_generator import generate_storyboard
from modules.prompt_generator import image_prompt, video_prompt, master_package
from modules.voice_generator import make_voiceover, make_srt
from modules.export_manager import export_project_zip

st.set_page_config(page_title="AI Indonesian Cooking Video Studio PRO", page_icon="🍲", layout="wide")
init_db()

st.markdown("""
<style>
/* Modern Cooking Studio — high contrast, light theme */
:root {
  color-scheme: light;
  --ink: #18231f;
  --muted: #52635b;
  --green: #16764a;
  --green-dark: #105c39;
  --cream: #f5f7f2;
  --line: #dce5dd;
}
html, body, [class*="css"] { font-family: "Inter", "Segoe UI", Arial, sans-serif; }
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
  background: var(--cream) !important;
  color: var(--ink) !important;
}
.block-container { padding-top: 2rem !important; padding-bottom: 3rem !important; max-width: 1450px; }
h1, h2, h3, h4, h5, h6, p, li, label, span, div, small {
  color: inherit;
}
[data-testid="stMarkdownContainer"], [data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li, [data-testid="stWidgetLabel"] p,
[data-testid="stCaptionContainer"], .stText, .stMarkdown {
  color: var(--ink) !important;
}
h1 { color: #173c2b !important; font-size: 2.15rem !important; font-weight: 800 !important; letter-spacing: -0.035em; }
h2 { color: #1b4934 !important; font-size: 1.65rem !important; font-weight: 750 !important; }
h3, h4 { color: #24563d !important; font-weight: 700 !important; }
[data-testid="stCaptionContainer"] p, .small-muted { color: var(--muted) !important; }
[data-testid="stSidebar"] {
  background: #ffffff !important;
  border-right: 1px solid var(--line);
}
[data-testid="stSidebar"] * { color: #263a30 !important; }
[data-testid="stSidebar"] [aria-checked="true"] {
  background: #e5f3e9 !important;
  border-radius: 10px !important;
  font-weight: 700 !important;
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
  color: #52635b !important;
}
div[data-testid="stMetric"] {
  background: #ffffff !important; border: 1px solid var(--line);
  padding: 18px !important; border-radius: 16px; box-shadow: 0 2px 8px rgba(20,50,30,.04);
}
[data-testid="stMetricLabel"], [data-testid="stMetricValue"], [data-testid="stMetricDelta"] {
  color: var(--ink) !important;
}
[data-testid="stMetricValue"] { font-weight: 800 !important; }
.stButton > button, .stDownloadButton > button, button[kind="primary"] {
  background: var(--green) !important; color: #ffffff !important;
  border: 1px solid var(--green) !important; border-radius: 10px !important;
  font-weight: 700 !important; min-height: 2.7rem;
}
.stButton > button:hover, .stDownloadButton > button:hover {
  background: var(--green-dark) !important; border-color: var(--green-dark) !important;
}
.stButton > button *, .stDownloadButton > button * { color: #ffffff !important; }
input, textarea, [data-baseweb="select"] > div {
  background: #ffffff !important; color: #18231f !important;
  border-color: #bdcdc1 !important; border-radius: 9px !important;
}
input::placeholder, textarea::placeholder { color: #718078 !important; opacity: 1 !important; }
[data-testid="stExpander"] {
  background: #ffffff !important; border: 1px solid var(--line) !important;
  border-radius: 13px !important; overflow: hidden;
}
[data-testid="stExpander"] summary, [data-testid="stExpander"] summary * {
  color: #1d4933 !important; font-weight: 700 !important;
}
[data-testid="stExpander"] [data-testid="stMarkdownContainer"] * { color: var(--ink) !important; }
[data-testid="stAlert"] { border-radius: 12px !important; }
[data-testid="stDataFrame"], [data-testid="stTable"] {
  background: #ffffff !important; border-radius: 12px; overflow: hidden;
}
[data-testid="stCode"], pre, code {
  color: #e9f5ed !important; background: #20352a !important;
  border-radius: 10px !important;
}
hr { border-color: var(--line) !important; }
a { color: #126b43 !important; font-weight: 600; }
@media (max-width: 800px) {
  .block-container { padding: 1rem 1rem 2rem !important; }
  h1 { font-size: 1.7rem !important; }
}
</style>
""", unsafe_allow_html=True)

def new_project(name, category, platform, duration):
    data = {
        "name": name, "category": category, "platform": platform, "duration": int(duration),
        "recipe": {}, "storyboard": [], "prompts": {}, "voiceover": "", "srt": "",
        "tasks": {k: False for k in ["Resep selesai","Storyboard selesai","Gambar referensi selesai","Video AI selesai","Voice-over selesai","Subtitle selesai","Editing selesai","QC selesai","Siap dipublikasikan"]}
    }
    return save_project(data)

st.sidebar.title("🍲 Cooking Studio PRO")
page = st.sidebar.radio("Navigasi", [
    "Dashboard", "Buat Project", "Recipe Studio", "Storyboard Studio",
    "AI Prompt Studio", "Female Voice Studio", "Production Tracker", "Export Project", "Panduan"
])
st.sidebar.caption("V1.0 • Local-first • Free-first")
st.sidebar.info("Google Flow dan CapCut dijalankan secara manual. Studio menyiapkan resep, prompt, naskah, subtitle, dan paket project.")

projects = list_projects()

if page == "Dashboard":
    st.title("AI Indonesian Cooking Video Studio PRO")
    st.caption("Studio produksi video tutorial kuliner Indonesia untuk TikTok dan Instagram Reels.")
    a,b,c = st.columns(3)
    a.metric("Total project", len(projects))
    b.metric("Kategori resep", 4)
    c.metric("Mode produksi", "Hybrid")
    st.subheader("Project terbaru")
    if projects:
        st.dataframe([{"Nama":p["name"],"Kategori":p["category"],"Platform":p["platform"],"Durasi":f'{p["duration"]} detik',"Diperbarui":p["updated_at"]} for p in projects], use_container_width=True, hide_index=True)
    else:
        st.info("Belum ada project. Buka menu **Buat Project** untuk memulai.")
    st.subheader("Alur produksi")
    cols = st.columns(5)
    for col, label, icon in zip(cols, ["Resep","Storyboard","Prompt AI","Voice-over","Editing & QC"], ["📖","🎬","🪄","🎙️","✂️"]):
        col.markdown(f"### {icon}")
        col.write(label)
    st.success("Semua data project disimpan di database lokal. Backup secara berkala melalui menu Export Project.")

elif page == "Buat Project":
    st.title("Buat Project Video")
    with st.form("new_project_form"):
        name = st.text_input("Nama project", placeholder="Contoh: Klepon Gula Merah")
        category = st.selectbox("Kategori", ["Makanan utama","Kue tradisional","Jajanan pasar","Minuman","Camilan modern"])
        platform = st.multiselect("Platform", ["TikTok","Instagram Reels"], default=["TikTok","Instagram Reels"])
        duration = st.select_slider("Durasi target (detik)", options=[30,35,40,45,50,55,60], value=50)
        submitted = st.form_submit_button("Buat Project", type="primary")
        if submitted:
            if not name.strip():
                st.error("Nama project wajib diisi.")
            else:
                pid = new_project(name.strip(), category, ", ".join(platform) or "TikTok", duration)
                st.success(f"Project berhasil dibuat. ID: {pid}")
                st.rerun()
    st.divider()
    st.subheader("Project tersimpan")
    if projects:
        for p in projects:
            with st.expander(f'{p["name"]} • {p["category"]}'):
                st.write(f'ID: {p["id"]} | {p["platform"]} | {p["duration"]} detik')
                if st.button("Hapus project", key=f'del_{p["id"]}'):
                    delete_project(p["id"])
                    st.warning("Project dihapus.")
                    st.rerun()

elif page == "Recipe Studio":
    st.title("Recipe Studio")
    if not projects:
        st.warning("Buat project terlebih dahulu.")
    else:
        opts = {f'{p["name"]} (#{p["id"]})':p["id"] for p in projects}
        selected = st.selectbox("Pilih project", list(opts))
        p = get_project(opts[selected])
        recipes = list(STARTER_RECIPES.keys())
        choice = st.selectbox("Pilih resep contoh atau masukkan nama sendiri", ["-- Ketik sendiri --"] + recipes)
        custom = st.text_input("Nama makanan/minuman", value="" if choice == "-- Ketik sendiri --" else choice)
        servings = st.number_input("Jumlah porsi", min_value=1, max_value=20, value=4)
        region = st.text_input("Asal daerah (opsional)", placeholder="Contoh: Jawa Tengah")
        if st.button("Buat resep", type="primary"):
            recipe = generate_recipe(custom, int(servings), region)
            p["recipe"] = recipe
            save_project(p)
            st.success("Resep disimpan ke project.")
            st.rerun()
        if p.get("recipe"):
            r = p["recipe"]
            st.subheader(r.get("name","Resep"))
            st.write(r.get("description",""))
            st.write(f'Porsi: {r.get("servings")} • Persiapan: {r.get("prep_time")} • Memasak: {r.get("cook_time")}')
            st.markdown("#### Bahan")
            for ing in r.get("ingredients", []):
                st.write(f'- {ing}')
            st.markdown("#### Langkah memasak")
            for i, step in enumerate(r.get("steps", []),1):
                st.write(f'{i}. {step}')
            st.caption("Resep bawaan merupakan titik awal. Verifikasi kembali takaran dan teknik sebelum publikasi.")

elif page == "Storyboard Studio":
    st.title("Storyboard Studio")
    if not projects:
        st.warning("Buat project terlebih dahulu.")
    else:
        opts = {f'{p["name"]} (#{p["id"]})':p["id"] for p in projects}
        selected = st.selectbox("Pilih project", list(opts))
        p = get_project(opts[selected])
        if not p.get("recipe"):
            st.warning("Buat resep terlebih dahulu di Recipe Studio.")
        else:
            if st.button("Generate storyboard", type="primary"):
                p["storyboard"] = generate_storyboard(p["recipe"], p["duration"])
                save_project(p)
                st.success("Storyboard dibuat dan disimpan.")
                st.rerun()
            for s in p.get("storyboard", []):
                with st.expander(f'Scene {s["scene"]:02d} • {s["title"]} • {s["duration"]} detik', expanded=True):
                    st.write(s["visual"])
                    st.write("**Aktivitas:**", s["action"])
                    st.write("**Kamera:**", s["camera"])
                    st.write("**Narasi:**", s["voiceover"])
                    st.write("**Teks layar:**", s["onscreen"])

elif page == "AI Prompt Studio":
    st.title("AI Prompt Studio")
    if not projects:
        st.warning("Buat project terlebih dahulu.")
    else:
        opts = {f'{p["name"]} (#{p["id"]})':p["id"] for p in projects}
        selected = st.selectbox("Pilih project", list(opts))
        p = get_project(opts[selected])
        if not p.get("recipe"):
            st.warning("Buat resep terlebih dahulu.")
        else:
            if not p.get("storyboard"):
                st.info("Storyboard belum tersedia. Buat di menu Storyboard Studio.")
            else:
                for s in p["storyboard"]:
                    with st.expander(f'Scene {s["scene"]:02d} • {s["title"]}'):
                        ip = image_prompt(p["recipe"], s)
                        vp = video_prompt(p["recipe"], s)
                        st.markdown("**Image prompt (English)**")
                        st.code(ip, language="text")
                        st.markdown("**Google Flow video prompt (English)**")
                        st.code(vp, language="text")
                        st.markdown("**Negative prompt**")
                        st.code("cartoon, illustration, plastic-looking food, deformed hands, extra fingers, floating utensils, incorrect ingredients, inconsistent food appearance, text, logo, watermark, unrealistic physics, oversaturated colors", language="text")
                p["prompts"] = master_package(p["recipe"], p["storyboard"])
                save_project(p)

elif page == "Female Voice Studio":
    st.title("Female Voice Studio")
    if not projects:
        st.warning("Buat project terlebih dahulu.")
    else:
        opts = {f'{p["name"]} (#{p["id"]})':p["id"] for p in projects}
        selected = st.selectbox("Pilih project", list(opts))
        p = get_project(opts[selected])
        if not p.get("storyboard"):
            st.warning("Buat storyboard terlebih dahulu.")
        else:
            if st.button("Buat naskah narasi perempuan", type="primary"):
                p["voiceover"] = make_voiceover(p["storyboard"], p["recipe"])
                p["srt"] = make_srt(p["storyboard"])
                save_project(p)
                st.success("Naskah dan subtitle SRT berhasil dibuat.")
                st.rerun()
            if p.get("voiceover"):
                st.subheader("Naskah voice-over")
                st.text_area("Narasi Bahasa Indonesia", p["voiceover"], height=220)
                st.subheader("Subtitle SRT")
                st.code(p.get("srt",""), language="text")
                st.info("V1.0 menghasilkan naskah dan SRT, bukan file suara. Rekam suara sendiri atau gunakan fitur TTS gratis yang tersedia di CapCut.")

elif page == "Production Tracker":
    st.title("Production Tracker")
    if not projects:
        st.warning("Belum ada project.")
    else:
        opts = {f'{p["name"]} (#{p["id"]})':p["id"] for p in projects}
        selected = st.selectbox("Pilih project", list(opts))
        p = get_project(opts[selected])
        tasks = p.get("tasks", {})
        st.progress(sum(bool(v) for v in tasks.values()) / max(len(tasks),1))
        st.write(f'{sum(bool(v) for v in tasks.values())} dari {len(tasks)} pekerjaan selesai')
        for task, done in tasks.items():
            val = st.checkbox(task, value=bool(done), key=f'task_{p["id"]}_{task}')
            if val != bool(done):
                update_task(p["id"], task, val)
        st.caption("Checklist ini disimpan ke SQLite dan dapat dilanjutkan pada sesi berikutnya.")

elif page == "Export Project":
    st.title("Export Project")
    if not projects:
        st.warning("Belum ada project.")
    else:
        opts = {f'{p["name"]} (#{p["id"]})':p["id"] for p in projects}
        selected = st.selectbox("Pilih project", list(opts))
        p = get_project(opts[selected])
        if st.button("Siapkan ZIP project", type="primary"):
            data = export_project_zip(p)
            safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in p["name"])
            st.download_button("Download paket project ZIP", data=data, file_name=f"{safe}_production_package.zip", mime="application/zip")
        st.info("Paket berisi resep, storyboard, prompt, voice-over, subtitle, status produksi, dan panduan editing.")

elif page == "Panduan":
    st.title("Panduan Penggunaan")
    st.markdown("""
### Urutan kerja pemula
1. Buat project baru.
2. Buka Recipe Studio, pilih atau ketik nama resep lalu buat resep.
3. Buka Storyboard Studio dan generate storyboard.
4. Buka AI Prompt Studio, salin prompt gambar dan video per scene.
5. Buat gambar referensi dengan generator gambar yang tersedia.
6. Gunakan Google Flow untuk mengubah gambar menjadi klip video pendek.
7. Buka Female Voice Studio untuk membuat naskah dan subtitle.
8. Rekam suara atau gunakan TTS perempuan gratis yang tersedia di CapCut.
9. Susun klip, narasi, subtitle, dan musik di CapCut.
10. Tandai progres di Production Tracker.
11. Export paket project sebagai backup.

### Catatan biaya
Studio ini tidak memerlukan API berbayar. Generator gambar/video dan TTS pihak ketiga dapat memiliki kuota, watermark, batas resolusi, atau ketentuan lisensi masing-masing.

### Lokasi data
Database SQLite disimpan di `data/cooking_studio.db`. Folder project dan export berada di folder aplikasi.
""")
    st.warning("Sebelum mengunggah, periksa kembali resep, hasil AI, hak penggunaan musik, lisensi visual, dan ketentuan monetisasi platform.")
