import gradio as gr
import os
import subprocess
import glob
from TTS.api import TTS
# -------------------------------------------------------------
# AI Studio Core Backend Services
# -------------------------------------------------------------
def load_tts_model():
    """Lazy load the Coqui XTTS-v2 model to avoid out-of-memory on init."""
    print("Loading XTTS-v2 for High-Quality Text-to-Speech...")
    # Using gpu=True assuming this runs on Colab.
    # We load standard XTTS-v2
    return TTS("tts_models/multilingual/multi-dataset/xtts_v2", gpu=True)
tts_model = None
def generate_video(text, source_image, ref_audio_for_voice):
    global tts_model
    
    # ---------------------------------------------------------
    # 1. Validation Setup
    # ---------------------------------------------------------
    if not text or text.strip() == "":
        return None, "Error: Prompt text required."
    if not source_image:
        return None, "Error: You must upload an Avatar image."
    if not ref_audio_for_voice:
        return None, "Error: You must provide a reference audio for XTTS Voice Cloning. Upload a short 5-10 second clip of the voice you want!"
    try:
        if tts_model is None:
            tts_model = load_tts_model()
        # ---------------------------------------------------------
        # 2. Text-to-Speech (XTTS Generation)
        # ---------------------------------------------------------
        out_audio_path = os.path.abspath("temp_output.wav")
        print(f"Generating TTS audio with cloned voice to {out_audio_path}...")
        
        tts_model.tts_to_file(
            text=text,
            file_path=out_audio_path,
            speaker_wav=ref_audio_for_voice,
            language="en"
        )
        print("TTS Generation complete!")
        # ---------------------------------------------------------
        # 3. Avatar Lip Sync Generation (SadTalker)
        # ---------------------------------------------------------
        result_dir = os.path.abspath("./results")
        os.makedirs(result_dir, exist_ok=True)
        
        sadtalker_path = os.path.abspath("SadTalker/inference.py")
        if not os.path.exists(sadtalker_path):
            return None, "SadTalker not found. Did you run setup.sh?"
        # We pass the generated audio and the user's avatar image to SadTalker
        # Using GFPGAN enhancer to make the face crystal clear
        import sys
        sadtalker_cmd = [
            sys.executable, sadtalker_path,
            "--driven_audio", out_audio_path,
            "--source_image", os.path.abspath(source_image),
            "--result_dir", result_dir,
            "--still",                          # fewer head movements ideal for portraits
            "--preprocess", "crop",             # crop to face strictly
            "--enhancer", "gfpgan"              # use Face Restoration for HD quality
        ]
        
        print("Starting SadTalker generation... This will take a moment.")
        # We use subprocess to isolate the script execution, preventing dependency conflicts
        subprocess.run(sadtalker_cmd, check=True)
        print("SadTalker visual generation complete!")
        
        # ---------------------------------------------------------
        # 4. Cleanup & Return
        # ---------------------------------------------------------
        # Find the newly generated mp4 from SadTalker folder
        videos = glob.glob(f"{result_dir}/*/*.mp4") + glob.glob(f"{result_dir}/*.mp4")
        if not videos:
            return None, "Error: Generation finished but no video output found."
        
        latest_video = max(videos, key=os.path.getctime)
        return latest_video, "Pipeline Execution Successful!"
    except subprocess.CalledProcessError as e:
        return None, f"Video Generation Error: {e}"
    except Exception as e:
        return None, f"Runtime Error: {str(e)}"
# -------------------------------------------------------------
# Gradio Web UI / Frontend Prototype
# -------------------------------------------------------------
with gr.Blocks(title="VDAM AI Studio Core", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🎬 VDAM AI Studio Core Prototype")
    gr.Markdown("A standalone platform showcasing custom *Voice-Cloned Text-to-Speech* and *HD Avatar Lip-Sync*, running completely independent from Google APIs. Share this public link to test!")
    
    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### 1. Avatar Inputs")
            avatar_image = gr.Image(label="Avatar Portrait (Static Image)", type="filepath")
            ref_audio = gr.Audio(label="Reference Voice Audio (for Voice Cloning)", type="filepath")
            
        with gr.Column(scale=1):
            gr.Markdown("### 2. The Script")
            text_input = gr.Textbox(
                label="Text for Avatar to Speak", 
                placeholder="Type the dialogue here...", 
                lines=5
            )
            generate_btn = gr.Button("🚀 Generate HD Avatar Video", variant="primary", size="lg")
            
        with gr.Column(scale=1):
            gr.Markdown("### 3. Output Result")
            output_video = gr.Video(label="Final Generated Video")
            status_text = gr.Textbox(label="Status Logs", interactive=False)
            
    # Trigger the full pipeline when button is clicked
    generate_btn.click(
        fn=generate_video,
        inputs=[text_input, avatar_image, ref_audio],
        outputs=[output_video, status_text]
    )
if __name__ == "__main__":
    # share=True tells Gradio to create an auto-expiring public web link
    print("Booting AI Studio Server...")
    demo.queue().launch(share=True)

