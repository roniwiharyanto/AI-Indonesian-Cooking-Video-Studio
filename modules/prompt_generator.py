NEGATIVE = "cartoon, illustration, plastic-looking food, deformed hands, extra fingers, floating utensils, incorrect ingredients, inconsistent food appearance, unrealistic physics, text, logo, watermark, oversaturated colors, blurry image"

def image_prompt(recipe, scene):
    food=recipe.get("name","Indonesian food")
    return (f"Photorealistic educational food photography for an Indonesian cooking tutorial about {food}. "
            f"{scene.get('visual','Show the cooking process clearly.')}. Authentic Indonesian ingredients and kitchen utensils, "
            "accurate food texture and natural colors, realistic home kitchen, clean composition, soft natural window lighting, "
            "professional culinary photography, clear instructional framing, vertical 9:16 composition, no text, no logo.")

def video_prompt(recipe, scene):
    food=recipe.get("name","Indonesian food")
    return (f"Create a realistic vertical 9:16 cooking tutorial video, approximately {scene.get('duration',5)} seconds. "
            f"Subject: {food}. Action: {scene.get('action','Show the food preparation clearly.')}. "
            f"Visual direction: {scene.get('visual','Authentic Indonesian cooking process.')}. "
            f"Camera: {scene.get('camera','stable close-up')}. Use natural kitchen lighting, realistic hand movements, "
            "authentic ingredients and utensils, physically plausible cooking motion, consistent food appearance, "
            "documentary-style clarity, no sudden scene changes, no captions, no logos, no watermark.")

def master_package(recipe, storyboard):
    return {
        "image_prompts":[image_prompt(recipe,s) for s in storyboard],
        "video_prompts":[video_prompt(recipe,s) for s in storyboard],
        "negative_prompt":NEGATIVE
    }
