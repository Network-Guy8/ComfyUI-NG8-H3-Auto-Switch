# NG8 H3 Auto Switch

Automatic MiniMax H3 text-to-video and reference-to-video generation for ComfyUI with temporal scheduling, long generation and music guidance.

## Features

- Automatic T2V and R2V selection
- Six-step Turbo and eight-step reference generation
- Vantage V2 multiple image references
- Automatic duration detection from prompts
- Temporal generation with overlapping windows
- Progressive generation preview
- Dedicated Music ON/OFF switch
- Music uploading and soundtrack trimming
- Beat-driven conditioning
- Audio CFG guidance
- Optional RTX upscaling
- Video metadata support

## Music workflow

[Download the workflow](example_workflows/NG8_H3_Auto_Switch_Music.json)

[Download the unified Open WebUI skill](skills/ng8-minimax-h3-unified/SKILL.md)

## Installation

Run the following commands from your ComfyUI custom_nodes directory. Skip repositories already installed.

    git clone https://github.com/Network-Guy8/ComfyUI-NG8-H3-Auto-Switch.git

    git clone https://github.com/Network-Guy8/ComfyUI-NG8-OpenWebUI.git

    git clone https://github.com/Network-Guy8/ComfyUI-NG8-Metadata.git

    git clone https://github.com/Network-Guy8/ComfyUI-NG8-Image-Gallery.git

    git clone --branch ng8-custom --single-branch https://github.com/Network-Guy8/ComfyUI-MiniMaxH3-TemporalWindow-SpatialTiles.git

## Important temporal generation requirement

Use the ng8-custom branch of the temporal fork.

[NG8 Temporal Window fork](https://github.com/Network-Guy8/ComfyUI-MiniMaxH3-TemporalWindow-SpatialTiles/tree/ng8-custom)

Avoid installing duplicate copies of the upstream and customized temporal nodes.

## Additional dependencies

- [WAS Node Suite](https://github.com/WASasquatch/was-node-suite-comfyui)
- [MiniMax H3 Experiments](https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment)
- [KJNodes](https://github.com/kijai/ComfyUI-KJNodes)
- [rgthree](https://github.com/rgthree/rgthree-comfy)
- [VideoHelperSuite](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite)
- [ComfyUI Easy Use](https://github.com/yolain/ComfyUI-Easy-Use)
- Vantage Nodes V2
- Comfyroll Custom Nodes
- MiniMax H3 Turbo
- H3 resolution and sigma shift nodes
- NVIDIA RTX video nodes

Use ComfyUI Manager to identify remaining missing dependencies.

## Models

[MiniMax H3 models](https://huggingface.co/Comfy-Org/MiniMax-H3)

Select compatible local diffusion models, text encoders, video VAE, audio VAE, preview model and LoRAs.

Model weights are not included.

## Open WebUI and Ollama

1. Configure Open WebUI with your preferred Ollama model.
2. Select a vision-capable model for reference images.
3. Configure OPENWEBUI_URL and OPENWEBUI_API_KEY in the ComfyUI launch environment.
4. Install the unified skill.
5. Restart ComfyUI.
6. Open the example workflow.
7. Click Refresh / select model and skills.
8. Select your model and unified skill.
9. Click Apply.

[Open WebUI configuration instructions](https://github.com/Network-Guy8/ComfyUI-NG8-OpenWebUI#connection)

Keep credentials outside shared workflows and repositories.

## Unified skill installation

[Open SKILL.md](skills/ng8-minimax-h3-unified/SKILL.md)

Navigate to Workspace > Skills in Open WebUI.

Import the skill if supported or create a new skill named:

    ng8-minimax-h3-unified

Copy the description from the header and the instructions from the Markdown body.

Save and refresh the available skills in ComfyUI.

## Automatic duration

Begin your prompt with:

    Duration: 16 seconds

The music router determines the duration before trimming audio.

Duration priority:

1. Explicit prompt duration
2. Supported timeline duration
3. Remaining soundtrack when full track is enabled
4. Manual Seconds fallback

## Music controls

Use the dedicated MUSIC ON / OFF switch below the prompt.

| Mode | Description |
|---|---|
| Disabled | Native H3-generated audio |
| Music | Original soundtrack guidance |
| Beats | WAS beat-driven conditioning |
| Audio CFG | Audio-specific classifier-free guidance |

## Recommended settings

| Setting | Value |
|---|---|
| Music mode | Beats |
| Start seconds | 0 |
| Full track | False |
| FPS | 24 |
| Beats per bar | 0 |
| Tracker | Spectral flux |
| Beat source | Kick |
| Sound | Punch |
| Strength | 1.0 |
| End at | 1.0 |
| Maximum window frames | 192 |

## Soundtrack trimming

Use start_seconds to select the beginning of the music segment.

A 15-second offset with a requested duration of 12 seconds uses seconds 15 through 27.

Leave the WAS Audio Beat Map start setting at zero.

The original selected soundtrack is preserved for final export.

Exact synchronization of individual objects is not guaranteed.

## First generation

Start with Music and RTX upscaling disabled.

Select your local model files and configure Open WebUI.

Example prompt:

    Duration: 4 seconds

    A small woodland animal dances enthusiastically in front of
    an enormous silver boombox inside a neon-lit nightclub.
    Both speaker cones continuously pulse to the bass.
    Stationary camera and full-body framing.

## Troubleshooting

### Missing NG8 music nodes

Install NG8 H3 Auto Switch version 1.1.0 or later.

Restart ComfyUI and refresh the browser.

### Missing temporal inputs

Verify that the temporal fork is using the ng8-custom branch.

### Missing models or skills

Refresh the model and skills list in the NG8 Open WebUI node.

Check your server URL, API credentials and skill permissions.

### Incorrect duration

Check the NG8 Duration console message.

Use an explicit duration in the original prompt.

## Included nodes

- NG8 H3 Auto Switch
- NG8 H3 Preview Model Switch
- NG8 H3 Music Control
- NG8 H3 Music Audio Routing
- NG8 H3 Music Sampling
- NG8 H3 Music Switch
- NG8 H3 Music Off

## Credits

Thanks to the ComfyUI community and the developers of the supporting custom node packages.

Third-party packages and models retain their respective licenses.

## License

MIT

Network-Guy8
