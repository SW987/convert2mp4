import os
import subprocess
from pathlib import Path

def get_ffmpeg():
    """Get ffmpeg path from imageio-ffmpeg"""
    try:
        from imageio_ffmpeg import get_ffmpeg_exe
        ffmpeg_exe = get_ffmpeg_exe()
        if ffmpeg_exe and Path(ffmpeg_exe).exists():
            return ffmpeg_exe
    except Exception as e:
        print(f"Error getting ffmpeg: {e}")
    
    return None

def convert_dvd(folder, ffmpeg_exe):
    """Convert DVD folder to MP4"""
    video_ts = Path(folder) / "VIDEO_TS"
    
    if not video_ts.exists():
        print(f"[SKIP] No VIDEO_TS in {folder}")
        return False
    
    # Find main video files
    vobs = sorted(video_ts.glob("VTS_01_[1-9].VOB"))
    if not vobs:
        print(f"[SKIP] No VOB files in {folder}")
        return False
    
    output = f"{folder}.mp4"
    
    print(f"\n{'='*60}")
    print(f"Converting: {folder}")
    print(f"VOB files: {len(vobs)}")
    total_mb = sum(v.stat().st_size for v in vobs) / (1024*1024)
    print(f"Total size: {total_mb:.1f}MB")
    print(f"Output: {output}")
    print(f"{'='*60}\n")
    
    # Create file list for concat
    list_file = Path("filelist.txt")
    with open(list_file, 'w') as f:
        for v in vobs:
            # Use forward slashes and escape special chars for ffmpeg
            path_str = str(v.absolute()).replace('\\', '/')
            f.write(f"file '{path_str}'\n")
    
    # Convert with ffmpeg using NVIDIA GPU acceleration
    cmd = [
        ffmpeg_exe,
        "-f", "concat",
        "-safe", "0",
        "-i", str(list_file),
        "-c:v", "h264_nvenc",        # NVIDIA GPU encoder
        "-preset", "p5",             # p1 (fastest) to p7 (best quality) - p5 is good balance
        "-cq", "20",                 # Constant quality (lower = better, 0-51)
        "-rc", "vbr",                # Variable bitrate for better quality
        "-b:v", "0",                 # Let CQ control bitrate
        "-c:a", "aac",
        "-b:a", "192k",
        "-movflags", "+faststart",
        "-y",
        output
    ]
    
    try:
        print("Converting with NVIDIA GPU acceleration...")
        print("Progress will be shown by ffmpeg:\n")
        
        result = subprocess.run(cmd, check=True, capture_output=False)
        
        if Path(output).exists():
            out_size = Path(output).stat().st_size / (1024*1024)
            print(f"\n[OK] Successfully created {output} ({out_size:.1f}MB)\n")
            
            # Check for bonus content (VTS_02_*.VOB)
            bonus_vobs = sorted(video_ts.glob("VTS_02_[1-9].VOB"))
            if bonus_vobs:
                bonus_out = f"{folder}_bonus.mp4"
                print(f"[BONUS] Found bonus content! Converting to {bonus_out}...\n")
                
                with open(list_file, 'w') as f:
                    for v in bonus_vobs:
                        path_str = str(v.absolute()).replace('\\', '/')
                        f.write(f"file '{path_str}'\n")
                
                cmd[-1] = bonus_out
                subprocess.run(cmd, check=True, capture_output=False)
                
                if Path(bonus_out).exists():
                    bonus_size = Path(bonus_out).stat().st_size / (1024*1024)
                    print(f"[OK] Created {bonus_out} ({bonus_size:.1f}MB)\n")
            
            return True
        else:
            print(f"[ERROR] Output file was not created\n")
            return False
            
    except subprocess.CalledProcessError as e:
        print(f"\n[ERROR] Conversion failed: {e}\n")
        return False
    except KeyboardInterrupt:
        print(f"\n[CANCELLED] Interrupted by user\n")
        raise
    finally:
        list_file.unlink(missing_ok=True)

def main():
    print("\n" + "="*60)
    print("DVD TO MP4 CONVERTER".center(60))
    print("="*60 + "\n")
    
    # Get ffmpeg from moviepy/imageio
    print("Looking for ffmpeg...")
    ffmpeg_exe = get_ffmpeg()
    
    if not ffmpeg_exe:
        print("[ERROR] Could not find ffmpeg. Please ensure moviepy is installed.")
        print("Run: pip install moviepy imageio-ffmpeg")
        return
    
    print(f"[OK] Found ffmpeg: {ffmpeg_exe}\n")
    
    # Test ffmpeg
    try:
        result = subprocess.run([ffmpeg_exe, "-version"], capture_output=True, check=True)
        print("[OK] ffmpeg is working\n")
    except:
        print("[ERROR] ffmpeg test failed\n")
        return
    
    # DVD folders to convert
    folders = [
        "first birthday",
        "murree",
        "New folder (3)",
        "New folder (4)",
        "New folder (5)",
        "Wedding",
        "Wedding 2"
    ]
    
    print("="*60)
    print("CONVERTING DVDs TO MP4")
    print("="*60)
    
    success_count = 0
    total_count = 0
    
    # Convert each DVD
    for i, folder in enumerate(folders, 1):
        print(f"\n[{i}/{len(folders)}] Processing: {folder}")
        
        if not Path(folder).exists():
            print(f"[SKIP] Folder not found")
            continue
        
        total_count += 1
        try:
            if convert_dvd(folder, ffmpeg_exe):
                success_count += 1
        except KeyboardInterrupt:
            print("\n[CANCELLED] Stopping conversions...")
            break
        except Exception as e:
            print(f"[ERROR] Unexpected error: {e}\n")
    
    # Summary
    print("\n" + "="*60)
    print(f"CONVERSION COMPLETE: {success_count}/{total_count} successful")
    print("="*60)
    
    # List all created MP4 files
    mp4_files = sorted(Path(".").glob("*.mp4"))
    if mp4_files:
        print("\nOutput files created:")
        total_output_size = 0
        for mp4 in mp4_files:
            size_mb = mp4.stat().st_size / (1024*1024)
            total_output_size += size_mb
            print(f"  - {mp4.name} ({size_mb:.1f}MB)")
        print(f"\nTotal output size: {total_output_size:.1f}MB")
    else:
        print("\nNo output files were created.")
    
    print("\nAll done!\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted. Exiting.")
    except Exception as e:
        print(f"\n\nUnexpected error: {e}")

