def make_voiceover(storyboard, recipe):
    lines=[]
    for s in storyboard:
        text=s.get("voiceover","").strip()
        if text:
            lines.append(text)
    return "\n\n".join(lines)

def make_srt(storyboard):
    def stamp(seconds):
        h=seconds//3600; m=(seconds%3600)//60; sec=seconds%60
        return f"{h:02}:{m:02}:{sec:02},000"
    cursor=0
    blocks=[]
    for i,s in enumerate(storyboard,1):
        start=cursor; end=cursor+int(s.get("duration",5)); cursor=end
        text=s.get("voiceover",s.get("title","")).strip()
        blocks.append(f"{i}\n{stamp(start)} --> {stamp(end)}\n{text}\n")
    return "\n".join(blocks)
