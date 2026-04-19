import subprocess


class VideoAssembler:
    """
    Converts frame sequence → video using FFmpeg.
    """

    def __init__(self, fps=10):
        self.fps = fps

    # -----------------------------
    def build_video(self, frame_pattern, output="output.mp4"):

        cmd = [
            "ffmpeg",
            "-y",
            "-framerate", str(self.fps),
            "-i", frame_pattern,
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            output
        ]

        subprocess.run(cmd)

        return {
            "status": "video_created",
            "output": output
        }