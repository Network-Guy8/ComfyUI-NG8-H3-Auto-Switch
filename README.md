# NG8 H3 Auto Switch

Switch between text-to-video and reference-to-video in a single
MiniMax H3 ComfyUI workflow. An empty image input selects T2V.
An image batch selects R2V.

- **NG8 H3 Auto Switch** selects the model, conditioning, latent, and step
  count. Defaults are six steps for T2V and eight for R2V.
- **NG8 H3 Preview Model Switch** selects the model for a shared
  main-canvas preview and shared LoRAs.

Both nodes use lazy inputs to request the selected branch.
Connect an image loader that returns None or an empty batch when cleared.
Supply both model branches from your workflow.

Install through ComfyUI Manager once the release is active, or clone this
repository into custom_nodes, then restart ComfyUI.

MIT license.

## Music workflow

[Open the example workflow](example_workflows/NG8_H3_Auto_Switch_Music.json). The package registers the original two Auto Switch nodes and five music controls. Older standalone NG8 music node IDs remain separate.

1. Install this package and restart ComfyUI. For the example, install the separate packs listed below. Loading just the two Auto Switch nodes does not require those packs.
2. Select local H3 weights, LoRAs, VAEs, preview model and text encoder. Pick your own OpenWebUI model and configure its connection and NG8 unified prompting skill. Prompts and reference images may be sent to your configured OpenWebUI server.
3. Leave references empty for text generation or add a turnaround for reference generation. Set the resolution and test a short clip first.
4. Enable Music in Fast Groups, select a file or upload one, and choose Music, Beats or Audio CFG. Disabled uses generated audio. Beats routes rhythmic punches into conditioning and exports the selected original soundtrack.
5. Start the prompt with an explicit duration such as `Duration: 12 seconds`. An explicit duration takes priority over full track and the Seconds fallback. An ascending timeline starting at zero uses the last cue if the prompt gives no total. The offset applies before beat analysis and export. Leave the WAS start at zero.
6. Long Generation uses the schedule and window size from NG8 OpenWebUI. The workflow defaults to a 192-frame maximum. Audio CFG and long clips can substantially increase sampling time.

### Example dependencies

- [NG8 OpenWebUI](https://github.com/Network-Guy8/ComfyUI-NG8-OpenWebUI), [NG8 Metadata](https://github.com/Network-Guy8/ComfyUI-NG8-Metadata), [NG8 Image Gallery](https://github.com/Network-Guy8/ComfyUI-NG8-Image-Gallery)
- [NG8 temporal fork, ng8-custom branch](https://github.com/Network-Guy8/ComfyUI-MiniMaxH3-TemporalWindow-SpatialTiles/tree/ng8-custom)
- [WAS](https://github.com/WASasquatch/was-node-suite-comfyui), [H3 Experiments](https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment), [VideoHelperSuite](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite)
- Vantage Nodes V2, KJNodes, rgthree, Easy Use, Comfyroll, MiniMax H3 Turbo, H3 resolution and sigma shift nodes and the RTX video nodes. Check the missing-node list for your environment, including bypassed branches.

No model weights, music files, credentials or third-party node packs are bundled.
