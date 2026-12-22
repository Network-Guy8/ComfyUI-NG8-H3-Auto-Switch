"""NG8 H3 Auto Switch. MIT license, Copyright 2026 Network-Guy8."""

class AutoSwitch:
    CATEGORY = "NG8/H3"
    FUNCTION = "route"
    RETURN_TYPES = ("MODEL", "CONDITIONING", "LATENT", "INT")
    RETURN_NAMES = ("model", "positive", "latent", "steps")

    @classmethod
    def INPUT_TYPES(cls):
        required = {}
        for branch in ("text", "ref"):
            for key, kind in zip(("model", "positive", "latent"), cls.RETURN_TYPES):
                required[branch + "_" + key] = (kind, {"lazy": True})
        required["text_steps"] = ("INT", {"default": 6, "min": 1, "max": 100})
        required["ref_steps"] = ("INT", {"default": 8, "min": 1, "max": 100})
        return {"required": required, "optional": {"images": ("IMAGE",)}}

    @staticmethod
    def branch(images):
        return "ref" if images is not None and images.shape[0] else "text"

    def check_lazy_status(self, images=None, **inputs):
        prefix = self.branch(images) + "_"
        return [prefix + key for key in ("model", "positive", "latent")
                if inputs.get(prefix + key) is None]

    def route(self, images=None, **inputs):
        branch = self.branch(images)
        values = tuple(inputs[branch + "_" + key] for key in ("model","positive","latent","steps"))
        if any(x is None for x in values):
            raise ValueError("Missing H3 inputs for " + branch)
        print(f"[NG8 H3] {'R2V' if branch == 'ref' else 'T2V'} | {values[3]} steps")
        return values

NODE_CLASS_MAPPINGS = {"NG8H3AutoSwitch": AutoSwitch}
NODE_DISPLAY_NAME_MAPPINGS = {"NG8H3AutoSwitch": "NG8 H3 Auto Switch"}

class ModelSwitch:
    CATEGORY = "NG8/H3"
    FUNCTION = "route"
    RETURN_TYPES = ("MODEL",)

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text_model": ("MODEL", {"lazy": True}),
                "ref_model": ("MODEL", {"lazy": True}),
            },
            "optional": {"images": ("IMAGE",)},
        }

    def check_lazy_status(self, images=None, **models):
        key = AutoSwitch.branch(images) + "_model"
        return [key] if models.get(key) is None else []

    def route(self, images=None, **models):
        return (models[AutoSwitch.branch(images) + "_model"],)


NODE_CLASS_MAPPINGS["NG8H3ModelSwitch"] = ModelSwitch
NODE_DISPLAY_NAME_MAPPINGS["NG8H3ModelSwitch"] = "NG8 H3 Preview Model Switch"

from .music import NODE_CLASS_MAPPINGS as MUSIC_NODES
NODE_CLASS_MAPPINGS.update(MUSIC_NODES)
NODE_DISPLAY_NAME_MAPPINGS.update({
    "NG8H3MusicControl": "NG8 H3 Music Control",
    "NG8H3MusicAudio": "NG8 H3 Music Audio Routing",
    "NG8H3MusicSample": "NG8 H3 Music Sampling",
    "NG8H3MusicOff": "NG8 H3 Music Off",
    "NG8H3MusicGate": "NG8 H3 Music Switch",
})
WEB_DIRECTORY = "./web"
