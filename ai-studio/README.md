# Standalone AI Studio Core

This is the standalone core component for the **VDAM AI Studio**. It provides an end-to-end pipeline mapping:
`Text Input` + `Custom Voice Cloning` + `Image` -> `High-Quality Talking Avatar `.

It uses:
- **Coqui XTTS-v2** for Text-to-Speech & Voice Cloning.
- **SadTalker** & **GFPGAN** for realistic Lip-Syncing & visual enhancements.

---

## Testing via Google Colab (Highly Recommended)

Because your local machine (Dell Inspiron) does not have a high-end dedicated NVIDIA GPU with 8GB+ VRAM, this project has been built utilizing `gradio`. This means you can drop these files into a free Google Colab instance, use their free GPU infrastructure, and immediately generate a public, shareable URL to text the demo with your team!

### Deployment Steps:

1. **Host the Code**
   The easiest way is to push this `ai-studio` folder to a GitHub repository so you can simply clone it down into Google Colab. (Alternatively, zip this folder and upload it directly alongside the Notebook).

2. **Open a New Colab Notebook**
   Go to [Google Colab](https://colab.research.google.com/) and create a "New Notebook".

3. **Enable GPU**
   Click `Runtime` -> `Change runtime type` -> Select **T4 GPU** (or any available GPU) and save.

4. **Run the Code Blocks**

   **Cell 1: Get Code**
   ```bash
   # If you pushed to github, clone it. (Replace link with yours!)
   !git clone https://github.com/your-username/vdam-ai-studio.git
   %cd vdam-ai-studio
   ```

   **Cell 2: Setup Models**
   ```bash
   !bash setup.sh
   # This will install PyTorch, clone SadTalker, and download all required GBs of Neural Network weights!
   ```

   **Cell 3: Launch URL**
   ```bash
   !python app.py
   # Wait for the logs to read "Running on public URL: https://XXXXXX.gradio.live"
   ```

5. **Share the Link!**
   Click the generated `.gradio.live` link. A beautifully designed web interface will open up. You can share this link with anyone anywhere, and they can try generating their own avatars using your custom AI models!

---

### What happens when you're ready for full VDAM production?
Once this single component is tested and approved, we will simply deploy this exact folder to a production cloud server (like *AWS, RunPod, or Lambda*). We will remove `gradio` and replace it with `FastAPI` to expose native endpoints (e.g. `POST /generate`), which your VDAM site can connect to securely in the background.
