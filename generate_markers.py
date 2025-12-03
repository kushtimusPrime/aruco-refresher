#!/usr/bin/env python3
"""
ArUco Marker Generator
Generates ArUco markers from DICT_ARUCO_ORIGINAL dictionary (IDs 0-1023)
"""

import cv2
import numpy as np
import os

def generate_markers():
    output_dir = "markers"

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Created directory: {output_dir}")

    aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_ARUCO_ORIGINAL)

    marker_size = 800
    border_bits = 1

    print(f"Generating ArUco markers (DICT_ARUCO_ORIGINAL)...")
    print(f"Marker size: {marker_size}x{marker_size} pixels")
    print(f"Total markers to generate: 1024 (IDs 0-1023)")

    for marker_id in range(1024):
        marker_image = cv2.aruco.generateImageMarker(aruco_dict, marker_id, marker_size, borderBits=border_bits)

        output_path = os.path.join(output_dir, f"marker_{marker_id}.png")
        cv2.imwrite(output_path, marker_image)

        if (marker_id + 1) % 100 == 0:
            print(f"Generated {marker_id + 1}/1024 markers...")

    print(f"✓ Successfully generated 1024 markers in '{output_dir}/' directory")

if __name__ == "__main__":
    generate_markers()
