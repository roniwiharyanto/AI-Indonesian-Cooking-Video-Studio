STARTER_RECIPES = {
    "Klepon": {
        "description":"Kue tradisional berbentuk bola dari tepung ketan beraroma pandan, berisi gula merah dan dilapisi kelapa parut.",
        "ingredients":["250 g tepung ketan","50 g tepung beras (opsional untuk tekstur)","180–220 ml air pandan, tuang bertahap","100 g gula merah, sisir halus","150 g kelapa parut","1/4 sdt garam"],
        "steps":["Kukus kelapa parut dengan sedikit garam sekitar 10 menit agar lebih awet dan harum.","Campur tepung ketan dan tepung beras. Tuang air pandan sedikit demi sedikit sampai adonan dapat dipulung.","Ambil sedikit adonan, pipihkan, isi gula merah, lalu tutup rapat dan bulatkan.","Didihkan air dalam panci. Masukkan klepon secara bertahap.","Rebus sampai klepon mengapung dan lanjutkan sebentar hingga matang.","Angkat, tiriskan, lalu gulingkan pada kelapa parut kukus."]
    },
    "Es Cendol": {
        "description":"Minuman tradisional dengan cendol, santan, gula merah cair, dan es.",
        "ingredients":["100 g tepung beras","25 g tepung tapioka","600 ml air pandan/suji","1/4 sdt garam","200 g gula merah","150 ml air untuk sirup","400 ml santan matang dan dingin","Es batu secukupnya"],
        "steps":["Masak gula merah dengan air hingga larut, saring dan dinginkan.","Campur tepung beras, tapioka, air pandan, dan garam sampai rata.","Masak sambil diaduk hingga mengental dan matang.","Cetak adonan melalui cetakan cendol ke dalam air es.","Susun cendol, santan, sirup gula merah, dan es dalam gelas.","Sajikan segera dalam keadaan dingin."]
    },
    "Nasi Goreng Kampung": {
        "description":"Nasi goreng rumahan dengan bumbu bawang, cabai, kecap, dan pelengkap sederhana.",
        "ingredients":["2 piring nasi putih dingin","2 siung bawang putih","4 butir bawang merah","2 cabai merah (sesuaikan)","1 butir telur","1 sdm kecap manis","1/2 sdt garam","1/4 sdt merica","2 sdm minyak","Irisan daun bawang dan timun untuk pelengkap"],
        "steps":["Haluskan bawang merah, bawang putih, dan cabai.","Panaskan minyak, tumis bumbu sampai harum dan matang.","Sisihkan bumbu, masukkan telur lalu orak-arik.","Masukkan nasi, aduk hingga terurai dan tercampur bumbu.","Tambahkan kecap, garam, dan merica. Aduk hingga panas merata.","Sajikan dengan daun bawang dan pelengkap."]
    },
    "Pisang Goreng": {
        "description":"Camilan pisang berbalut adonan tepung yang digoreng hingga keemasan.",
        "ingredients":["5 buah pisang kepok matang","120 g tepung terigu","1 sdm tepung beras","1 sdm gula","1/4 sdt garam","150 ml air (sesuaikan)","Minyak untuk menggoreng"],
        "steps":["Kupas pisang dan belah sesuai selera.","Campur tepung terigu, tepung beras, gula, dan garam.","Tuang air sedikit demi sedikit sampai adonan cukup kental untuk melapisi pisang.","Panaskan minyak dengan api sedang.","Celupkan pisang ke adonan lalu goreng sampai kuning keemasan.","Tiriskan dan sajikan hangat."]
    }
}

def generate_recipe(name, servings=4, region=""):
    key = next((k for k in STARTER_RECIPES if k.lower()==name.lower()), None)
    if key:
        base=STARTER_RECIPES[key]
        scale=servings/4
        ingredients=[]
        for item in base["ingredients"]:
            ingredients.append(item + (f" (acuan {servings} porsi)" if servings != 4 else ""))
        return {"name":key,"description":base["description"],"region":region or "Indonesia","servings":servings,
                "prep_time":"15–25 menit (perkiraan)","cook_time":"15–35 menit (perkiraan)",
                "ingredients":ingredients,"steps":base["steps"],
                "tips":["Siapkan dan ukur bahan sebelum mulai memasak.","Sesuaikan tingkat manis, asin, dan pedas dengan selera.","Pastikan makanan matang dan ditangani secara higienis."],
                "source_note":"Resep dasar internal untuk draft konten; uji praktik dan verifikasi takaran sebelum publikasi."}
    return {"name":name.strip(),"description":f"Draft resep untuk {name}. Lengkapi dan verifikasi resep sebelum produksi.","region":region or "Indonesia",
            "servings":servings,"prep_time":"Perlu ditentukan","cook_time":"Perlu ditentukan",
            "ingredients":["Masukkan bahan utama dan takarannya","Masukkan bumbu dan pelengkap"],
            "steps":["Siapkan dan bersihkan bahan.","Lakukan persiapan sesuai resep yang telah diverifikasi.","Masak dengan urutan dan waktu yang benar.","Periksa kematangan dan sajikan."],
            "tips":["Lengkapi resep dengan sumber tepercaya atau uji masak."],
            "source_note":"Ini adalah kerangka resep, bukan resep tervalidasi. Lengkapi bahan, takaran, waktu, dan teknik sebelum digunakan."}
