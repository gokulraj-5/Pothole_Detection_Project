import os
import subprocess
import tempfile
import streamlit as st
from ultralytics import YOLO
import shutil

# -------------------------------------------------
# ffmpeg path
# -------------------------------------------------
FFMPEG_PATH = r"D:\Projects\pothole_detection_project\ffmpeg\bin\ffmpeg.exe"


def make_browser_playable(input_video):
    output_video = input_video.replace(".avi", "_fixed.mp4").replace(".mp4", "_fixed.mp4")
    cmd = [
        FFMPEG_PATH, "-y",
        "-i", input_video,
        "-vcodec", "libx264",
        "-acodec", "aac",
        "-movflags", "faststart",
        output_video
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return output_video


def get_latest_subfolder(parent_dir):
    subfolders = [
        os.path.join(parent_dir, d)
        for d in os.listdir(parent_dir)
        if os.path.isdir(os.path.join(parent_dir, d))
    ]
    return max(subfolders, key=os.path.getmtime)


def get_latest_file(folder):
    files = [os.path.join(folder, f) for f in os.listdir(folder)]
    return max(files, key=os.path.getmtime)


# -------------------------------------------------
# Page Config
# -------------------------------------------------
st.set_page_config(
    page_title="Pothole Detection System",
    page_icon="🛣️",
    layout="centered"
)

st.title("🛣️ Pothole Detection & Tracking")
st.markdown("YOLO-based Image & Video Detection System")

# -------------------------------------------------
# Load Model (cached)
# -------------------------------------------------
@st.cache_resource
def load_model():
    return YOLO("models/best.pt")


model = load_model()

# -------------------------------------------------
# Sidebar Controls
# -------------------------------------------------
st.sidebar.header("⚙️ Settings")

task = st.sidebar.selectbox(
    "Select Task",
    ["Image Detection", "Video Detection", "Video Tracking"]
)

confidence = st.sidebar.slider(
    "Confidence Threshold",
    0.1, 1.0, 0.4, 0.05
)

# -------------------------------------------------
# File Upload
# -------------------------------------------------
if task == "Image Detection":
    uploaded_file = st.file_uploader(
        "Upload Image",
        type=["jpg", "jpeg", "png"]
    )
else:
    uploaded_file = st.file_uploader(
        "Upload Video",
        type=["mp4", "avi"]
    )

# -------------------------------------------------
# Run Detection / Tracking
# -------------------------------------------------
if uploaded_file is not None:
    st.success("File uploaded successfully ✅")

    if st.button("🚀 Run Detection"):
        with st.spinner("Processing... Please wait ⏳"):

            # Save uploaded file
            suffix = os.path.splitext(uploaded_file.name)[1]
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                tmp.write(uploaded_file.read())
                input_path = tmp.name

            parent_dir = "outputs/streamlit"

            # ---------------- IMAGE DETECTION ----------------
            if task == "Image Detection":

                image_output_dir = "outputs/streamlit/image_detection"
                shutil.rmtree(image_output_dir, ignore_errors=True)

                model.predict(
                    source=input_path,
                    conf=confidence,
                    save=True,
                    project="outputs/streamlit",
                    name="image_detection"
                )

                img_path = get_latest_file(image_output_dir)

                st.success("✅ Image detection completed")
                st.subheader("📊 Detection Output")
                st.image(img_path, use_container_width=True)

            # ---------------- VIDEO DETECTION ----------------
            elif task == "Video Detection":
                model.predict(
                    source=input_path,
                    conf=confidence,
                    save=True,
                    project=parent_dir,
                    name="video_detection"
                )

                output_dir = os.path.join(parent_dir, "video_detection")
                raw_video = get_latest_file(output_dir)

                fixed_video = make_browser_playable(raw_video)

                st.success("✅ Video detection completed")
                st.subheader("📊 Detection Output")
                st.video(fixed_video)

            # ---------------- VIDEO TRACKING ----------------
            elif task == "Video Tracking":
                model.track(
                    source=input_path,
                    conf=confidence,
                    tracker="bytetrack.yaml",
                    persist=True,
                    save=True,
                    project=parent_dir,
                    name="video_tracking"
                )

                output_dir = os.path.join(parent_dir, "video_tracking")
                raw_video = get_latest_file(output_dir)

                fixed_video = make_browser_playable(raw_video)

                st.success("✅ Video tracking completed")
                st.subheader("📊 Detection Output")
                st.video(fixed_video)

            # Cleanup
            os.remove(input_path)

else:
    if task == "Image Detection":
        st.info("⬆️ Please upload an image to begin pothole detection")
    elif task == "Video Detection":
        st.info("⬆️ Please upload a video to begin pothole detection")
    else:
        st.info("⬆️ Please upload a video to begin pothole tracking")