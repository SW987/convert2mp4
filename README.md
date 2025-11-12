# DVD to MP4 Converter

A Python script to convert DVD folders (VIDEO_TS) to MP4 format using **NVIDIA GPU acceleration** for fast, high-quality video encoding.

## 🚀 Features

- **GPU Accelerated**: Uses NVIDIA NVENC (h264_nvenc) for 3-5x faster encoding
- **Batch Processing**: Converts multiple DVDs automatically
- **Bonus Content Detection**: Automatically finds and converts bonus features
- **High Quality**: Uses constant quality encoding (CQ 20) with variable bitrate
- **Progress Tracking**: Shows real-time ffmpeg progress during conversion
- **Auto-Detection**: Automatically finds and uses ffmpeg from moviepy

## 📋 Requirements

- Python 3.x
- NVIDIA GPU (RTX 20/30/40 series or newer recommended)
- Updated NVIDIA drivers

## 🔧 Installation

1. Clone this repository:
```bash
git clone https://github.com/SW987/convert2mp4.git
cd convert2mp4
```

2. Install required Python packages:
```bash
pip install moviepy imageio-ffmpeg
```

3. Ensure your NVIDIA drivers are up to date

## 📖 Usage

1. Place your DVD folders (containing VIDEO_TS directories) in the same directory as the script

2. Edit the `folders` list in the script to match your DVD folder names:
```python
folders = [
    "first birthday",
    "murree",
    "Wedding",
    # Add your folder names here
]
```

3. Run the script:
```bash
python convert_with_moviepy.py
```

4. The script will:
   - Verify ffmpeg is available
   - Process each DVD folder
   - Create MP4 files with the same name as the folder
   - Automatically detect and convert bonus content

## ⚙️ Configuration

### Quality Settings

The script uses these default settings optimized for home videos:

- **Encoder**: h264_nvenc (NVIDIA GPU)
- **Preset**: p5 (balanced speed/quality)
- **Quality**: CQ 20 (0-51, lower = better)
- **Audio**: AAC 192kbps

### Adjusting Encoding Speed/Quality

Edit line 56 in `convert_with_moviepy.py` to change the preset:

```python
"-preset", "p5",  # Change this value
```

**Available presets:**
- `p1` - Fastest (lowest quality)
- `p4` - Fast (good quality)
- `p5` - Balanced (recommended) ✅
- `p6` - Slower (better quality)
- `p7` - Slowest (best quality)

### Adjusting Video Quality

Edit line 57 to change the quality level:

```python
"-cq", "20",  # Change this value (0-51, lower = better)
```

Recommended CQ values:
- **18** - Very high quality (larger files)
- **20** - High quality (recommended) ✅
- **23** - Good quality (smaller files)
- **26** - Lower quality (much smaller files)

## 📊 Performance

With NVIDIA GPU acceleration:
- **Speed**: 2-10x realtime (depending on GPU model)
- **Time per DVD**: ~10-25 minutes (vs 45-90 minutes on CPU)
- **GPU**: RTX 4050 and newer recommended
- **CPU Usage**: Minimal - frees up CPU for other tasks

## 📁 Output

The script creates MP4 files in the same directory:
- `foldername.mp4` - Main content
- `foldername_bonus.mp4` - Bonus content (if detected)

All videos include:
- H.264 video codec (GPU accelerated)
- AAC audio codec
- Fast-start enabled (web streaming optimized)

## 🛠️ Troubleshooting

### "h264_nvenc not found" error
- Update your NVIDIA drivers to the latest version
- Ensure your GPU supports NVENC (GTX 600 series or newer)

### "Could not find ffmpeg" error
- Run: `pip install --upgrade moviepy imageio-ffmpeg`

### Slow encoding
- Check GPU usage in Task Manager > Performance > GPU > Video Encode
- Try a faster preset (p1, p2, p3)
- Ensure GPU drivers are updated

## 📝 Notes

- The script skips folders without VIDEO_TS directories
- VOB files must follow the pattern: `VTS_01_[1-9].VOB` for main content
- Bonus content follows pattern: `VTS_02_[1-9].VOB`
- Original DVD folders are preserved (not deleted)

## 📄 License

Free to use and modify for personal use.

## 👤 Author

**Saad Waseem** - [SW987](https://github.com/SW987)

---

For detailed usage instructions, see `GPU_CONVERSION_README.txt`

