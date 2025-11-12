DVD TO MP4 CONVERTER - GPU ACCELERATED
===============================================

This script converts DVD folders to MP4 using NVIDIA GPU acceleration (RTX 4050).

SETUP INSTRUCTIONS:
-------------------
1. Install Python (if not already installed)
2. Install required packages:
   pip install moviepy imageio-ffmpeg

3. Make sure you have the latest NVIDIA drivers installed

USAGE:
------
Simply run: python convert_with_moviepy.py

The script will automatically:
- Find and use ffmpeg from moviepy
- Use your NVIDIA RTX 4050 GPU for fast encoding
- Convert all DVDs listed in the script
- Create MP4 files with good quality

GPU SETTINGS:
-------------
- Encoder: h264_nvenc (NVIDIA hardware encoder)
- Preset: p5 (balanced speed/quality)
- Quality: CQ 20 (constant quality)
- Audio: AAC 192kbps

EXPECTED PERFORMANCE:
--------------------
With RTX 4050 GPU acceleration:
- Each DVD: ~10-25 minutes (vs 45-90 min on CPU)
- Total for 7 DVDs: ~1-3 hours (vs 5-10 hours on CPU)
- 3-5x faster than CPU encoding

ADJUSTING QUALITY/SPEED:
------------------------
In the code, you can change the preset (line 56):
- p1 = Fastest (lowest quality)
- p4 = Fast (good quality)
- p5 = Balanced (CURRENT - recommended)
- p6 = Slower (better quality)
- p7 = Slowest (best quality)

For home videos, p5 is perfect!

FOLDERS TO CONVERT:
-------------------
The script is currently set to convert these folders:
1. first birthday
2. murree
3. New folder (3)
4. New folder (4)
5. New folder (5)
6. Wedding
7. Wedding 2

Each folder should contain a VIDEO_TS subdirectory with VOB files.

MONITORING GPU USAGE:
---------------------
While converting, you can check GPU usage in:
- Task Manager > Performance > GPU > Video Encode

OUTPUT:
-------
Creates MP4 files with same name as folder:
- "first birthday.mp4"
- "murree.mp4"
- etc.

Also automatically detects and converts bonus content if present
(creates separate "_bonus.mp4" files)

TROUBLESHOOTING:
----------------
If you get an error about h264_nvenc not found:
- Update your NVIDIA drivers
- Make sure GPU is enabled
- Script will show the error message from ffmpeg

===============================================
Questions? The code is well-commented!

