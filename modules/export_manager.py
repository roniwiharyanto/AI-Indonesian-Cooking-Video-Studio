import io, zipfile, json
from datetime import datetime

def export_project_zip(project):
    mem=io.BytesIO()
    with zipfile.ZipFile(mem,"w",zipfile.ZIP_DEFLATED) as z:
        z.writestr("project/project.json",json.dumps(project,ensure_ascii=False,indent=2))
        recipe=project.get("recipe",{})
        z.writestr("recipe/resep.json",json.dumps(recipe,ensure_ascii=False,indent=2))
        md=["# "+project.get("name","Project"),"", "## Resep",recipe.get("description",""),"",
            f'Porsi: {recipe.get("servings","-")}',"","## Bahan"]
        md += ["- "+x for x in recipe.get("ingredients",[])]
        md += ["","## Langkah memasak"]
        md += [f"{i}. {x}" for i,x in enumerate(recipe.get("steps",[]),1)]
        z.writestr("recipe/resep.md","\n".join(md))
        sb=project.get("storyboard",[])
        z.writestr("storyboard/storyboard.json",json.dumps(sb,ensure_ascii=False,indent=2))
        for s in sb:
            from modules.prompt_generator import image_prompt, video_prompt
            folder=f'prompts/scene_{s["scene"]:02d}'
            z.writestr(folder+"_image.txt",image_prompt(recipe,s))
            z.writestr(folder+"_google_flow.txt",video_prompt(recipe,s))
        z.writestr("voiceover/narasi.txt",project.get("voiceover",""))
        z.writestr("subtitles/subtitle.srt",project.get("srt",""))
        z.writestr("production/status.json",json.dumps(project.get("tasks",{}),ensure_ascii=False,indent=2))
        z.writestr("editing/panduan_capcut.txt",
                   "1. Buat project baru dengan rasio 9:16.\n2. Import klip sesuai urutan scene.\n3. Trim sesuai storyboard.\n4. Tambahkan voice-over.\n5. Tambahkan subtitle SRT atau teks manual.\n6. Tambahkan musik berlisensi sesuai penggunaan.\n7. Periksa audio, visual, resep, dan ekspor MP4 H.264.")
        z.writestr("README.txt","Paket produksi AI Indonesian Cooking Video Studio PRO. Periksa resep, hak penggunaan visual/audio, dan kualitas hasil sebelum publikasi.")
    mem.seek(0)
    return mem.getvalue()
