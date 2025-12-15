#!/usr/bin/env python3
"""
아이콘 생성 스크립트
이미지 변환 앱을 위한 아이콘을 생성합니다
"""

from PIL import Image, ImageDraw, ImageFont
import os
import subprocess
import shutil

def create_icon_image(size=1024):
    """
    아이콘 이미지를 생성합니다
    
    Args:
        size (int): 이미지 크기 (픽셀)
    
    Returns:
        PIL.Image: 생성된 이미지
    """
    # 투명 배경 이미지 생성
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 배경 원 그리기 (그라데이션 효과를 위한 여러 원)
    center = size // 2
    radius = int(size * 0.4)
    
    # 외곽 원 (어두운 파란색)
    draw.ellipse(
        [center - radius, center - radius, center + radius, center + radius],
        fill=(30, 144, 255, 255),  # 도저한 파란색
        outline=(20, 100, 200, 255),
        width=int(size * 0.02)
    )
    
    # 내부 원 (밝은 파란색)
    inner_radius = int(radius * 0.7)
    draw.ellipse(
        [center - inner_radius, center - inner_radius, 
         center + inner_radius, center + inner_radius],
        fill=(70, 180, 255, 255)
    )
    
    # 화살표 그리기 (변환을 나타냄)
    arrow_size = int(size * 0.3)
    arrow_thickness = int(size * 0.08)
    
    # 왼쪽 화살표 (입력)
    left_x = center - int(size * 0.25)
    draw.rectangle(
        [left_x - arrow_size // 2, center - arrow_thickness // 2,
         left_x + arrow_size // 2, center + arrow_thickness // 2],
        fill=(255, 255, 255, 255)
    )
    # 화살표 머리
    points = [
        (left_x + arrow_size // 2, center),
        (left_x + arrow_size // 2 + arrow_size // 3, center - arrow_size // 4),
        (left_x + arrow_size // 2 + arrow_size // 3, center + arrow_size // 4)
    ]
    draw.polygon(points, fill=(255, 255, 255, 255))
    
    # 오른쪽 화살표 (출력)
    right_x = center + int(size * 0.25)
    draw.rectangle(
        [right_x - arrow_size // 2, center - arrow_thickness // 2,
         right_x + arrow_size // 2, center + arrow_thickness // 2],
        fill=(255, 255, 255, 255)
    )
    # 화살표 머리
    points = [
        (right_x - arrow_size // 2, center),
        (right_x - arrow_size // 2 - arrow_size // 3, center - arrow_size // 4),
        (right_x - arrow_size // 2 - arrow_size // 3, center + arrow_size // 4)
    ]
    draw.polygon(points, fill=(255, 255, 255, 255))
    
    # 중앙에 작은 이미지 아이콘 (선택사항)
    icon_size = int(size * 0.15)
    icon_y = center - int(size * 0.1)
    draw.rectangle(
        [center - icon_size // 2, icon_y - icon_size // 2,
         center + icon_size // 2, icon_y + icon_size // 2],
        fill=(255, 255, 255, 200),
        outline=(255, 255, 255, 255),
        width=int(size * 0.01)
    )
    
    return img

def create_iconset():
    """
    .iconset 디렉토리를 생성하고 여러 크기의 아이콘을 만듭니다
    """
    iconset_dir = "icon.iconset"
    
    # 기존 디렉토리 삭제
    if os.path.exists(iconset_dir):
        shutil.rmtree(iconset_dir)
    
    os.makedirs(iconset_dir)
    
    # macOS가 요구하는 아이콘 크기들
    sizes = [
        (16, "icon_16x16.png"),
        (32, "icon_16x16@2x.png"),
        (32, "icon_32x32.png"),
        (64, "icon_32x32@2x.png"),
        (128, "icon_128x128.png"),
        (256, "icon_128x128@2x.png"),
        (256, "icon_256x256.png"),
        (512, "icon_256x256@2x.png"),
        (512, "icon_512x512.png"),
        (1024, "icon_512x512@2x.png")
    ]
    
    print("🎨 아이콘 이미지 생성 중...")
    for size, filename in sizes:
        img = create_icon_image(size)
        filepath = os.path.join(iconset_dir, filename)
        img.save(filepath, "PNG")
        print(f"   ✓ {filename} ({size}x{size}) 생성 완료")
    
    return iconset_dir

def convert_to_icns(iconset_dir, output_path="icon.icns"):
    """
    .iconset을 .icns 파일로 변환합니다
    
    Args:
        iconset_dir (str): .iconset 디렉토리 경로
        output_path (str): 출력 .icns 파일 경로
    """
    print(f"\n🔄 .icns 파일 변환 중...")
    
    # iconutil을 사용하여 변환
    result = subprocess.run(
        ["iconutil", "-c", "icns", iconset_dir, "-o", output_path],
        capture_output=True,
        text=True
    )
    
    if result.returncode == 0:
        print(f"✅ {output_path} 생성 완료!")
        return True
    else:
        print(f"❌ 변환 실패: {result.stderr}")
        return False

def main():
    """메인 함수"""
    print("🖼️  ImageConverter 앱 아이콘 생성 시작\n")
    
    # .iconset 생성
    iconset_dir = create_iconset()
    
    # .icns 변환
    if convert_to_icns(iconset_dir):
        # .iconset 디렉토리 정리
        shutil.rmtree(iconset_dir)
        print(f"\n🧹 임시 파일 정리 완료")
        
        # Resources 디렉토리로 복사
        resources_dir = "ImageConverter.app/Contents/Resources"
        if os.path.exists(resources_dir):
            dest_path = os.path.join(resources_dir, "icon.icns")
            shutil.copy("icon.icns", dest_path)
            print(f"✅ {dest_path}로 복사 완료!")
        else:
            print(f"⚠️  {resources_dir} 디렉토리가 없습니다. 앱 번들을 먼저 생성하세요.")
    else:
        print("\n❌ 아이콘 생성 실패")

if __name__ == "__main__":
    main()

