def generate_storyboard(recipe, total_duration=50):
    name=recipe.get("name","masakan Indonesia")
    steps=recipe.get("steps",[])
    # Allocate time with hook, ingredients, preparation, process, reveal, CTA.
    base=[
        ("HOOK", "Tampilkan hasil akhir makanan paling menggugah selera.", "Close-up / macro, slow push-in", f"Lihat hasil {name.lower()} yang menggugah selera ini!"),
        ("BAHAN", "Tampilkan bahan utama dan bumbu tersusun rapi dari atas.", "Top-down overhead shot", "Siapkan semua bahan dan bumbu yang dibutuhkan."),
        ("PERSIAPAN", "Tampilkan bahan dicuci, dipotong, dihaluskan, atau dicampur sesuai resep.", "Overhead dan close-up tangan", "Kita mulai dengan menyiapkan bahan-bahannya."),
    ]
    process_count=max(1,min(3,len(steps)))
    for i in range(process_count):
        step=steps[i] if i < len(steps) else "Lanjutkan proses memasak sesuai resep."
        base.append((f"PROSES {i+1}",step,"Close-up aktivitas memasak yang relevan",step))
    base += [
        ("HASIL AKHIR",f"Tampilkan {name.lower()} yang sudah matang dan disajikan dengan rapi.","Food beauty shot, slow push-in","Nah, {0} siap dinikmati.".format(name)),
        ("CTA","Tampilkan hidangan dan ajakan berinteraksi.","Static close-up dengan ruang teks","Simpan resep ini dan ikuti untuk ide masakan Indonesia lainnya!")
    ]
    n=len(base)
    weights=[1.0]+[1.0]*(n-1)
    # Distribute exact duration, minimum 3 seconds each.
    remaining=max(total_duration, n*3)
    durations=[remaining//n]*n
    for i in range(remaining % n): durations[i]+=1
    result=[]
    for idx,(title,visual,camera,voice) in enumerate(base):
        action=steps[min(max(idx-3,0),len(steps)-1)] if steps and title.startswith("PROSES") else visual
        result.append({"scene":idx+1,"title":title,"duration":durations[idx],"visual":visual,"action":action,
                       "camera":camera,"voiceover":voice,"onscreen":title.title()})
    return result
