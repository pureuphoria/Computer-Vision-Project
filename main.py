import cv2
import mediapipe as mp
import pygame
import random
import math
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Interactive Particle System")
clock = pygame.time.Clock()

def is_peace_sign(landmarks):
    index_tip = landmarks[8]
    index_is_up = index_tip.y < landmarks[5].y and index_tip.y < landmarks[6].y

    middle_tip = landmarks[12]
    middle_is_up = middle_tip.y < landmarks[9].y and middle_tip.y < landmarks[10].y

    ring_curled = landmarks[16].y > landmarks[13].y
    pinky_curled = landmarks[20].y > landmarks[17].y

    return index_is_up and middle_is_up and ring_curled and pinky_curled

def is_only_index_up(landmarks):
    index_tip = landmarks[8]
    index_mcp = landmarks[5]
    
    index_is_up = (index_tip.y < index_mcp.y) and (index_tip.y < landmarks[6].y)
    
    middle_curled = landmarks[12].y > landmarks[9].y
    ring_curled = landmarks[16].y > landmarks[13].y
    pinky_curled = landmarks[20].y > landmarks[17].y
    
    return index_is_up and middle_curled and ring_curled and pinky_curled

def is_five_fingers_up(landmarks):
    fingers_extended = (
        landmarks[8].y < landmarks[6].y and
        landmarks[12].y < landmarks[10].y and
        landmarks[16].y < landmarks[14].y and
        landmarks[20].y < landmarks[18].y
    )
    thumb_extended = abs(landmarks[4].x - landmarks[17].x) > 0.15
    return fingers_extended and thumb_extended

def is_fist(landmarks):
    fingers_curled = (
        landmarks[8].y > landmarks[6].y and
        landmarks[12].y > landmarks[10].y and
        landmarks[16].y > landmarks[14].y and
        landmarks[20].y > landmarks[18].y
    )
    return fingers_curled


class Particle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.target_x = x
        self.target_y = y
        self.color = (0, 255, 255)

    def update(self):
        dx = self.target_x - self.x
        dy = self.target_y - self.y
        self.x += dx * 0.6
        self.y += dy * 0.6

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), 3)

def get_line_points_3d(x1, y1, x2, y2, num_points):
    points = []
    for i in range(num_points):
        t = i / max(1, num_points - 1)
        x = x1 + (x2 - x1) * t
        y = y1 + (y2 - y1) * t
        z = random.uniform(-15, 15)
        points.append((x, y, z, x))
    return points

def generate_text_coords_3d():
    h_size = 40
    w_size = 25
    row1_coords = []
    row2_coords = []
    
    center_x, center_y = 0, 0
    
    # ROW 1: SREDNJA SOLA
    rx = center_x - 180
    ry = center_y - 85
    
    # S
    row1_coords.extend(get_line_points_3d(rx + w_size, ry, rx, ry, 10))
    row1_coords.extend(get_line_points_3d(rx, ry, rx, ry + h_size // 2, 10))
    row1_coords.extend(get_line_points_3d(rx, ry + h_size // 2, rx + w_size, ry + h_size // 2, 10))
    row1_coords.extend(get_line_points_3d(rx + w_size, ry + h_size // 2, rx + w_size, ry + h_size, 10))
    row1_coords.extend(get_line_points_3d(rx + w_size, ry + h_size, rx, ry + h_size, 10))
    
    # R
    rx += 35
    row1_coords.extend(get_line_points_3d(rx, ry + h_size, rx, ry, 15))
    row1_coords.extend(get_line_points_3d(rx, ry, rx + w_size, ry, 10))
    row1_coords.extend(get_line_points_3d(rx + w_size, ry, rx + w_size, ry + h_size // 2, 10))
    row1_coords.extend(get_line_points_3d(rx + w_size, ry + h_size // 2, rx, ry + h_size // 2, 10))
    row1_coords.extend(get_line_points_3d(rx, ry + h_size // 2, rx + w_size, ry + h_size, 12))

    # E
    rx += 35
    row1_coords.extend(get_line_points_3d(rx, ry, rx, ry + h_size, 15))
    row1_coords.extend(get_line_points_3d(rx, ry, rx + w_size, ry, 10))
    row1_coords.extend(get_line_points_3d(rx, ry + h_size // 2, rx + w_size - 5, ry + h_size // 2, 8))
    row1_coords.extend(get_line_points_3d(rx, ry + h_size, rx + w_size, ry + h_size, 10))

    # D
    rx += 35
    row1_coords.extend(get_line_points_3d(rx, ry, rx, ry + h_size, 15))
    row1_coords.extend(get_line_points_3d(rx, ry, rx + w_size - 5, ry, 10))
    row1_coords.extend(get_line_points_3d(rx + w_size - 5, ry, rx + w_size, ry + h_size // 4, 8))
    row1_coords.extend(get_line_points_3d(rx + w_size, ry + h_size // 4, rx + w_size, ry + h_size * 3 // 4, 10))
    row1_coords.extend(get_line_points_3d(rx + w_size, ry + h_size * 3 // 4, rx + w_size - 5, ry + h_size, 8))
    row1_coords.extend(get_line_points_3d(rx + w_size - 5, ry + h_size, rx, ry + h_size, 10))

    # N
    rx += 35
    row1_coords.extend(get_line_points_3d(rx, ry + h_size, rx, ry, 15))
    row1_coords.extend(get_line_points_3d(rx, ry, rx + w_size, ry + h_size, 15))
    row1_coords.extend(get_line_points_3d(rx + w_size, ry + h_size, rx + w_size, ry, 15))

    # J
    rx += 35
    row1_coords.extend(get_line_points_3d(rx + w_size, ry, rx + w_size, ry + h_size - 10, 12))
    row1_coords.extend(get_line_points_3d(rx + w_size, ry + h_size - 10, rx + w_size - 15, ry + h_size, 10))
    row1_coords.extend(get_line_points_3d(rx + w_size - 15, ry + h_size, rx, ry + h_size - 5, 10))

    # A
    rx += 40
    row1_coords.extend(get_line_points_3d(rx, ry + h_size, rx + w_size // 2, ry, 12))
    row1_coords.extend(get_line_points_3d(rx + w_size // 2, ry, rx + w_size, ry + h_size, 12))
    row1_coords.extend(get_line_points_3d(rx + 5, ry + h_size // 2, rx + w_size - 5, ry + h_size // 2, 8))

    # SOLA
    rx += 55
    row1_coords.extend(get_line_points_3d(rx + w_size, ry, rx, ry, 10))
    row1_coords.extend(get_line_points_3d(rx, ry, rx, ry + h_size // 2, 10))
    row1_coords.extend(get_line_points_3d(rx, ry + h_size // 2, rx + w_size, ry + h_size // 2, 10))
    row1_coords.extend(get_line_points_3d(rx + w_size, ry + h_size // 2, rx + w_size, ry + h_size, 10))
    row1_coords.extend(get_line_points_3d(rx + w_size, ry + h_size, rx, ry + h_size, 10))

    # O
    rx += 35
    row1_coords.extend(get_line_points_3d(rx, ry, rx + w_size, ry, 10))
    row1_coords.extend(get_line_points_3d(rx + w_size, ry, rx + w_size, ry + h_size, 12))
    row1_coords.extend(get_line_points_3d(rx + w_size, ry + h_size, rx, ry + h_size, 10))
    row1_coords.extend(get_line_points_3d(rx, ry + h_size, rx, ry, 12))

    # L
    rx += 35
    row1_coords.extend(get_line_points_3d(rx, ry, rx, ry + h_size, 15))
    row1_coords.extend(get_line_points_3d(rx, ry + h_size, rx + w_size, ry + h_size, 10))

    # A
    rx += 35
    row1_coords.extend(get_line_points_3d(rx, ry + h_size, rx + w_size // 2, ry, 12))
    row1_coords.extend(get_line_points_3d(rx + w_size // 2, ry, rx + w_size, ry + h_size, 12))
    row1_coords.extend(get_line_points_3d(rx + 5, ry + h_size // 2, rx + w_size - 5, ry + h_size // 2, 8))

    # ROW 2: RAVNE JE ZAKON
    rx2 = center_x - 190
    ry2 = center_y + 35

    # R
    row2_coords.extend(get_line_points_3d(rx2, ry2 + h_size, rx2, ry2, 15))
    row2_coords.extend(get_line_points_3d(rx2, ry2, rx2 + w_size, ry2, 10))
    row2_coords.extend(get_line_points_3d(rx2 + w_size, ry2, rx2 + w_size, ry2 + h_size // 2, 10))
    row2_coords.extend(get_line_points_3d(rx2 + w_size, ry2 + h_size // 2, rx2, ry2 + h_size // 2, 10))
    row2_coords.extend(get_line_points_3d(rx2, ry2 + h_size // 2, rx2 + w_size, ry2 + h_size, 12))

    # A
    rx2 += 35
    row2_coords.extend(get_line_points_3d(rx2, ry2 + h_size, rx2 + w_size // 2, ry2, 12))
    row2_coords.extend(get_line_points_3d(rx2 + w_size // 2, ry2, rx2 + w_size, ry2 + h_size, 12))
    row2_coords.extend(get_line_points_3d(rx2 + 5, ry2 + h_size // 2, rx2 + w_size - 5, ry2 + h_size // 2, 8))

    # V
    rx2 += 35
    row2_coords.extend(get_line_points_3d(rx2, ry2, rx2 + w_size // 2, ry2 + h_size, 12))
    row2_coords.extend(get_line_points_3d(rx2 + w_size // 2, ry2 + h_size, rx2 + w_size, ry2, 12))

    # N
    rx2 += 35
    row2_coords.extend(get_line_points_3d(rx2, ry2 + h_size, rx2, ry2, 15))
    row2_coords.extend(get_line_points_3d(rx2, ry2, rx2 + w_size, ry2 + h_size, 15))
    row2_coords.extend(get_line_points_3d(rx2 + w_size, ry2 + h_size, rx2 + w_size, ry2, 15))

    # E
    rx2 += 35
    row2_coords.extend(get_line_points_3d(rx2, ry2, rx2, ry2 + h_size, 15))
    row2_coords.extend(get_line_points_3d(rx2, ry2, rx2 + w_size, ry2, 10))
    row2_coords.extend(get_line_points_3d(rx2, ry2 + h_size // 2, rx2 + w_size - 5, ry2 + h_size // 2, 8))
    row2_coords.extend(get_line_points_3d(rx2, ry2 + h_size, rx2 + w_size, ry2 + h_size, 10))

    # JE
    rx2 += 45
    row2_coords.extend(get_line_points_3d(rx2 + w_size, ry2, rx2 + w_size, ry2 + h_size - 10, 12))
    row2_coords.extend(get_line_points_3d(rx2 + w_size, ry2 + h_size - 10, rx2 + w_size - 15, ry2 + h_size, 10))
    row2_coords.extend(get_line_points_3d(rx2 + w_size - 15, ry2 + h_size, rx2, ry2 + h_size - 5, 10))
    
    rx2 += 35
    row2_coords.extend(get_line_points_3d(rx2, ry2, rx2, ry2 + h_size, 15))
    row2_coords.extend(get_line_points_3d(rx2, ry2, rx2 + w_size, ry2, 10))
    row2_coords.extend(get_line_points_3d(rx2, ry2 + h_size // 2, rx2 + w_size - 5, ry2 + h_size // 2, 8))
    row2_coords.extend(get_line_points_3d(rx2, ry2 + h_size, rx2 + w_size, ry2 + h_size, 10))

    # ZAKON
    rx2 += 45
    row2_coords.extend(get_line_points_3d(rx2, ry2, rx2 + w_size, ry2, 10))
    row2_coords.extend(get_line_points_3d(rx2 + w_size, ry2, rx2, ry2 + h_size, 15))
    row2_coords.extend(get_line_points_3d(rx2, ry2 + h_size, rx2 + w_size, ry2 + h_size, 10))

    rx2 += 35
    row2_coords.extend(get_line_points_3d(rx2, ry2 + h_size, rx2 + w_size // 2, ry2, 12))
    row2_coords.extend(get_line_points_3d(rx2 + w_size // 2, ry2, rx2 + w_size, ry2 + h_size, 12))
    row2_coords.extend(get_line_points_3d(rx2 + 5, ry2 + h_size // 2, rx2 + w_size - 5, ry2 + h_size // 2, 8))

    rx2 += 35
    row2_coords.extend(get_line_points_3d(rx2, ry2, rx2, ry2 + h_size, 15))
    row2_coords.extend(get_line_points_3d(rx2 + w_size, ry2, rx2, ry2 + h_size // 2, 10))
    row2_coords.extend(get_line_points_3d(rx2, ry2 + h_size // 2, rx2 + w_size, ry2 + h_size, 10))

    rx2 += 35
    row2_coords.extend(get_line_points_3d(rx2, ry2, rx2 + w_size, ry2, 10))
    row2_coords.extend(get_line_points_3d(rx2 + w_size, ry2, rx2 + w_size, ry2 + h_size, 12))
    row2_coords.extend(get_line_points_3d(rx2 + w_size, ry2 + h_size, rx2, ry2 + h_size, 10))
    row2_coords.extend(get_line_points_3d(rx2, ry2 + h_size, rx2, ry2, 12))

    rx2 += 35
    row2_coords.extend(get_line_points_3d(rx2, ry2 + h_size, rx2, ry2, 15))
    row2_coords.extend(get_line_points_3d(rx2, ry2, rx2 + w_size, ry2 + h_size, 15))
    row2_coords.extend(get_line_points_3d(rx2 + w_size, ry2 + h_size, rx2 + w_size, ry2, 15))

    return row1_coords + row2_coords

def generate_galaxy_base_data(num_points):
    galaxy_data = []
    arms = 3
    for i in range(num_points):
        r = random.uniform(10, 200)
        arm_index = i % arms
        base_angle = (arm_index * 2 * math.pi / arms) + (r * 0.025) + random.uniform(-0.05, 0.05)
        z = random.uniform(-20, 20)
        galaxy_data.append((r, base_angle, z))
    return galaxy_data

def generate_cube_base_data(num_points):
    cube_data = []
    size = 140
    base_edges = [
        ((-size,-size,-size), (size,-size,-size)),
        ((size,-size,-size), (size,size,-size)),
        ((size,size,-size), (-size,size,-size)),
        ((-size,size,-size), (-size,-size,-size)),
        ((-size,-size,size), (size,-size,size)),
        ((size,-size,size), (size,size,size)),
        ((size,size,size), (-size,size,size)),
        ((-size,size,size), (-size,-size,size)),
        ((-size,-size,-size), (-size,-size,size)),
        ((size,-size,-size), (size,-size,size)),
        ((size,size,-size), (size,size,size)),
        ((-size,size,-size), (-size,size,size))
    ]
    edges = []
    for p1, p2 in base_edges:
        edges.append((p1, p2))
        edges.append(((p1[0]+4, p1[1]+4, p1[2]), (p2[0]+4, p2[1]+4, p2[2])))
        edges.append(((p1[0]-4, p1[1]-4, p1[2]), (p2[0]-4, p2[1]-4, p2[2])))
    
    pts_per_edge = max(1, num_points // len(edges))
    for edge in edges:
        p1, p2 = edge
        for i in range(pts_per_edge):
            t = i / max(1, pts_per_edge - 1)
            x = p1[0] + (p2[0] - p1[0]) * t
            y = p1[1] + (p2[1] - p1[1]) * t
            z = p1[2] + (p2[2] - p1[2]) * t
            cube_data.append((x, y, z))
            
    while len(cube_data) < num_points:
        cube_data.append((random.uniform(-size, size), random.uniform(-size, size), random.uniform(-size, size)))
        
    return cube_data

def generate_sphere_base_data(num_points):
    sphere_data = []
    radius = 110
    num_latitudes = 8
    num_longitudes = 12
    for lat_i in range(num_latitudes):
        phi = math.pi * (lat_i + 1) / (num_latitudes + 1) - math.pi / 2
        r_ring = radius * math.cos(phi)
        z_ring = radius * math.sin(phi)
        pts_in_ring = 35
        for j in range(pts_in_ring):
            theta = 2 * math.pi * j / pts_in_ring
            x = r_ring * math.cos(theta)
            y = r_ring * math.sin(theta)
            sphere_data.append((x, y, z_ring))
    for lon_i in range(num_longitudes):
        theta = 2 * math.pi * lon_i / num_longitudes
        pts_in_ring = 35
        for j in range(pts_in_ring):
            phi = math.pi * j / pts_in_ring - math.pi / 2
            r_ring = radius * math.cos(phi)
            z_ring = radius * math.sin(phi)
            x = r_ring * math.cos(theta)
            y = r_ring * math.sin(theta)
            sphere_data.append((x, y, z_ring))
    while len(sphere_data) < num_points:
        u = random.uniform(0, 1)
        v = random.uniform(0, 1)
        theta = u * 2.0 * math.pi
        phi = math.acos(2.0 * v - 1.0)
        r = radius * 0.95
        x = r * math.sin(phi) * math.cos(theta)
        y = r * math.sin(phi) * math.sin(theta)
        z = r * math.cos(phi)
        sphere_data.append((x, y, z))
    return sphere_data

text_base_data = generate_text_coords_3d()
TOTAL_PARTICLES = max(len(text_base_data), 1400)
particles = [Particle(random.randint(0, WIDTH), random.randint(0, HEIGHT)) for _ in range(TOTAL_PARTICLES)]
galaxy_base_data = generate_galaxy_base_data(TOTAL_PARTICLES)
cube_base_data = generate_cube_base_data(TOTAL_PARTICLES)
sphere_base_data = generate_sphere_base_data(TOTAL_PARTICLES)

HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),        
    (0, 5), (5, 6), (6, 7), (7, 8),        
    (5, 9), (9, 10), (10, 11), (11, 12),  
    (9, 13), (13, 14), (14, 15), (15, 16),
    (13, 17), (17, 18), (18, 19), (19, 20),
    (0, 17)                                
]


base_options = python.BaseOptions(model_asset_path='hand_landmarker.task')
options = vision.HandLandmarkerOptions(
    base_options=base_options,
    running_mode=vision.RunningMode.IMAGE,
    num_hands=1,
    min_hand_detection_confidence=0.5,
    min_hand_presence_confidence=0.5,
    min_tracking_confidence=0.3
)
detector = vision.HandLandmarker.create_from_options(options)

cap = cv2.VideoCapture(0)


running = True
current_mode = "CLOUD"
smoothed_hand_pos = None
last_known_velocity = [0, 0]
text_center = [WIDTH // 2, HEIGHT // 2]
prev_mode = "CLOUD"
spin_angle = 0.0
cube_angle = 0.0
sphere_angle = 0.0
text_wave_time = 0.0

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    success, frame = cap.read()
    if not success:
        continue

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
    results = detector.detect(mp_image)

    raw_hand_pos = None

    if results.hand_landmarks:
        for hand_landmarks in results.hand_landmarks:
            if is_peace_sign(hand_landmarks):
                current_mode = "TEXT"
            elif is_only_index_up(hand_landmarks):
                current_mode = "GALAXY"
                
            elif is_five_fingers_up(hand_landmarks):
                current_mode = "CUBE"
            elif is_fist(hand_landmarks):
                current_mode = "SPHERE"

            palm_center = hand_landmarks[9] # Centr dlani ([9])
            raw_hand_pos = (int(palm_center.x * WIDTH), int(palm_center.y * HEIGHT))

            points = []
            for landmark in hand_landmarks:
                px, py = int(landmark.x * w), int(landmark.y * h)
                points.append((px, py))
                cv2.circle(frame, (px, py), 5, (0, 255, 0), -1)

            for connection in HAND_CONNECTIONS:
                pt1 = points[connection[0]]
                pt2 = points[connection[1]]
                cv2.line(frame, pt1, pt2, (255, 0, 0), 2)

    if raw_hand_pos:
        if smoothed_hand_pos is None:
            smoothed_hand_pos = raw_hand_pos
        else:
            vx = raw_hand_pos[0] - smoothed_hand_pos[0]
            vy = raw_hand_pos[1] - smoothed_hand_pos[1]
            last_known_velocity = [vx, vy]
            
            sx = smoothed_hand_pos[0] + vx * 0.7
            sy = smoothed_hand_pos[1] + vy * 0.7
            smoothed_hand_pos = (int(sx), int(sy))
    else:
        if smoothed_hand_pos is not None:
            smoothed_hand_pos = (
                int(smoothed_hand_pos[0] + last_known_velocity[0] * 0.5),
                int(smoothed_hand_pos[1] + last_known_velocity[1] * 0.5)
            )
            last_known_velocity[0] *= 0.8
            last_known_velocity[1] *= 0.8

    if current_mode != prev_mode:
        if smoothed_hand_pos:
            text_center = [smoothed_hand_pos[0], smoothed_hand_pos[1]]
        else:
            text_center = [WIDTH // 2, HEIGHT // 2]

    prev_mode = current_mode

    if smoothed_hand_pos:
        target_cx = smoothed_hand_pos[0]
        target_cy = smoothed_hand_pos[1]
        
        text_center[0] += (target_cx - text_center[0]) * 0.8
        text_center[1] += (target_cy - text_center[1]) * 0.8
        text_center[0] = max(50, min(WIDTH - 50, text_center[0]))
        text_center[1] = max(50, min(HEIGHT - 40, text_center[1]))

    if current_mode == "TEXT":
        text_wave_time += 0.05
        for i, p in enumerate(particles):
            p.color = (0, 255, 255)
            if i < len(text_base_data):
                x, y, z, orig_x = text_base_data[i]
                wave_offset = math.sin(text_wave_time + orig_x * 0.03) * 12
                depth_breathe = math.cos(text_wave_time * 0.7) * 8
                
                p.target_x = text_center[0] + x
                p.target_y = text_center[1] + y + wave_offset
            else:
                p.target_x, p.target_y = text_center[0], text_center[1]

    elif current_mode == "GALAXY":
        spin_angle += 0.025
        tilt_angle = math.radians(45)
        for i, p in enumerate(particles):
            p.color = (100, 200, 255)
            r, base_angle, z = galaxy_base_data[i]
            current_angle = base_angle + spin_angle
            x_3d = r * math.cos(current_angle)
            y_3d = r * math.sin(current_angle)
            rot_y = y_3d * math.cos(tilt_angle) - z * math.sin(tilt_angle)
            p.target_x = text_center[0] + x_3d
            p.target_y = text_center[1] + rot_y

    elif current_mode == "CUBE":
        cube_angle += 0.03
        cos_a = math.cos(cube_angle)
        sin_a = math.sin(cube_angle)
        for i, p in enumerate(particles):
            p.color = (255, 150, 50)
            x, y, z = cube_base_data[i]
            x1 = x * cos_a + z * sin_a
            z1 = -x * sin_a + z * cos_a
            y1 = y * math.cos(cube_angle * 0.7) - z1 * math.sin(cube_angle * 0.7)
            p.target_x = text_center[0] + x1
            p.target_y = text_center[1] + y1

    elif current_mode == "SPHERE":
        sphere_angle += 0.035
        cos_s = math.cos(sphere_angle)
        sin_s = math.sin(sphere_angle)
        for i, p in enumerate(particles):
            p.color = (0, 255, 150)
            x, y, z = sphere_base_data[i]
            x1 = x * cos_s - z * sin_s
            z1 = x * sin_s + z * cos_s
            p.target_x = text_center[0] + x1
            p.target_y = text_center[1] + y

    for p in particles:
        p.update()

    screen.fill((10, 10, 20))
    for p in particles:
        p.draw(screen)
    pygame.display.flip()

    cv2.imshow('Webcam Hand Tracking', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

    clock.tick(60)

cap.release()
cv2.destroyAllWindows()
pygame.quit()