# Free local image backend (CPU, no API key)

Model: Stability AI SD-Turbo via Hugging Face `diffusers`, running on CPU.
Venv: `integrations/local-image-gen/.venv` (`./setup.sh --with-local-images`; on the build box it was `/workspace/anim-kits/tools-img/.venv`)
Generator: `local_image_gen.py`
Cache: `hf-cache/`

This is the free replacement for Gemini image models (HTTP 429 / quota) and for
lemo-opuscar's Codex CLI image generator (not signed in). Quality is much lower
than those paid/hosted tools; it is enough to unblock the interface.

## lemo-opuscar

`core/image/gen_image.py` now selects this backend automatically when Codex is
missing or not signed in, or when `LEMO_IMAGE_BACKEND=local`.

    python core/image/gen_image.py --check
    python core/image/gen_image.py "prompt" --aspect 16:9 --out DIR --name BASE

Set `LEMO_IMAGE_BACKEND=codex` to force the original Codex path.

## stickman

    node skills/directing-stickman-videos/scripts/local-image-adapter.mjs image \
      --prompt prompt.txt --output out.png [--aspect 16:9] [--reference file.png]

Gemini `gemini-media.mjs image` is unchanged and still needs a working quota.
