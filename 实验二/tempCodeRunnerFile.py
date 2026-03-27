  # """尝试加载默认视频"""
        # # 方式1：使用脚本所在目录的相对路径
        # script_dir = Path(__file__).parent
        # default_video = script_dir / "视频播放" / "animal.mp4"
        
        # # 方式2：如果方式1失败，尝试从项目根目录
        # if not default_video.exists():
        #     root_dir = Path(__file__).parent.parent
        #     default_video = root_dir / "实验二" / "视频播放" / "animal.mp4"
        
        # # 方式3：如果仍然失败，尝试当前工作目录
        # if not default_video.exists():
        #     default_video = Path.cwd() / "实验二" / "视频播放" / "animal.mp4"
        
        # if default_video.exists():
        #     self.load_video_file(str(default_video))
        # else:
        #     self.ui.statusbar.showMessage(f"未找到默认视频，请手动打开。尝试路径：{default_video}")

    