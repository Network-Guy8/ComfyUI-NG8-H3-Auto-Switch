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
