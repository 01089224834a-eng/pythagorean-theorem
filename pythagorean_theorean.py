from vpython import *
import math
import random

scene = canvas(title="3D 우주선 거리 측정기", width=800, height=600)
scene.background = color.black
scene.forward = vec(-1, -0.7, -1)

# 세 축의 방향을 보여 주는 기준선
axis_length = 12
arrow(pos=vec(-axis_length, 0, 0), axis=vec(axis_length * 2, 0, 0), color=color.red, shaftwidth=0.03)
arrow(pos=vec(0, -axis_length, 0), axis=vec(0, axis_length * 2, 0), color=color.green, shaftwidth=0.03)
arrow(pos=vec(0, 0, -axis_length), axis=vec(0, 0, axis_length * 2), color=color.blue, shaftwidth=0.03)
label(pos=vec(axis_length, 0, 0), text="X", box=False, opacity=0, color=color.red)
label(pos=vec(0, axis_length, 0), text="Y", box=False, opacity=0, color=color.green)
label(pos=vec(0, 0, axis_length), text="Z", box=False, opacity=0, color=color.blue)

# 내 우주선 (중심) 객체를 하얀색 박스로 생성합니다.
my_ship = box(pos=vec(0,0,0), size=vec(1,1,1), color=color.white)

# 3개의 무작위 소행성을 보관할 리스트를 만듭니다.
asteroids = []
labels = []

# 반복문을 통해 소행성 3개를 무작위 위치에 만듭니다.
for i in range(3):
    rx = random.uniform(-10, 10)
    ry = random.uniform(-10, 10)
    rz = random.uniform(-10, 10)
    asteroids.append(sphere(pos=vec(rx, ry, rz), radius=0.5, color=color.red))
    # 각 소행성 근처에 거리 정보를 표시할 텍스트 라벨도 함께 만듭니다.
    labels.append(label(pos=vec(rx, ry, rz), text="", yoffset=15))

# 우주선에서 가장 가까운 소행성으로 뻗어나갈 레이저 선을 준비합니다.
laser = curve(pos=[my_ship.pos, my_ship.pos], color=color.yellow, radius=0.1)

# 가장 가까운 소행성까지의 직교 성분을 보여 주는 세 선분
x_leg = curve(pos=[my_ship.pos, my_ship.pos], color=color.red, radius=0.06)
y_leg = curve(pos=[my_ship.pos, my_ship.pos], color=color.green, radius=0.06)
z_leg = curve(pos=[my_ship.pos, my_ship.pos], color=color.blue, radius=0.06)
leg_labels = [
    label(text="", box=False, opacity=0, color=color.red, height=12),
    label(text="", box=False, opacity=0, color=color.green, height=12),
    label(text="", box=False, opacity=0, color=color.blue, height=12),
]

formula_text = wtext(text="가장 가까운 소행성: 계산 중...\n")

def midpoint(first, second):
    return (first + second) / 2

def hide_guides():
    for guide in (x_leg, y_leg, z_leg):
        guide.visible = False
    for guide_label in leg_labels:
        guide_label.visible = False

def show_guides(event):
    visible = event.checked
    for guide in (x_leg, y_leg, z_leg):
        guide.visible = visible
    for guide_label in leg_labels:
        guide_label.visible = visible

# 내 우주선 위치 제어 슬라이더 인터페이스 구성
scene.append_to_caption('\n\n--- 우주선 위치 제어 (피타고라스 연산) ---\n\n')

# 슬라이더 조작 시 호출될 빈 함수 (값은 루프 안에서 읽습니다)
def move_ship(s):
    pass 

# X축 조절 슬라이더
scene.append_to_caption('우주선 X축: ')
sl_x = slider(min=-10, max=10, value=0, bind=move_ship, length=300)
text_x = wtext(text=' 0.0\n\n')

# Y축 조절 슬라이더
scene.append_to_caption('우주선 Y축: ')
sl_y = slider(min=-10, max=10, value=0, bind=move_ship, length=300)
text_y = wtext(text=' 0.0\n\n')

# Z축 조절 슬라이더
scene.append_to_caption('우주선 Z축: ')
sl_z = slider(min=-10, max=10, value=0, bind=move_ship, length=300)
text_z = wtext(text=' 0.0\n\n')
scene.append_to_caption('직교 성분 표시: ')
checkbox(text=' 켜기', checked=True, bind=show_guides)
scene.append_to_caption('\n\n빨강=dx   초록=dy   파랑=dz   노랑=실제 거리 d\n')

while True:
    rate(30) # 초당 30프레임 업데이트
    
    # 슬라이더 값에 따라 우주선 위치를 즉시 업데이트합니다.
    my_ship.pos.x = sl_x.value
    my_ship.pos.y = sl_y.value
    my_ship.pos.z = sl_z.value
    
    # 변경된 값을 화면의 텍스트로 보여줍니다.
    text_x.text = f' {sl_x.value:.1f}\n\n'
    text_y.text = f' {sl_y.value:.1f}\n\n'
    text_z.text = f' {sl_z.value:.1f}\n\n'

    # 최소 거리를 찾기 위해 초기값을 아주 크게 설정합니다.
    min_dist = 9999
    closest_index = -1

    # 피타고라스 정리를 이용한 실시간 3차원 거리 계산
    for i in range(len(asteroids)):
        ast = asteroids[i]
        
        # 1. 3차원 두 점 사이의 거리 공식 (피타고라스)
        # 각 축의 위치 차이(변화량)를 구합니다.
        dx = ast.pos.x - my_ship.pos.x
        dy = ast.pos.y - my_ship.pos.y
        dz = ast.pos.z - my_ship.pos.z
        
        # 제곱의 합에 루트(math.sqrt)를 씌워 실제 직선거리를 구합니다.
        distance = math.sqrt(dx*dx + dy*dy + dz*dz)
        
        # 2. 구해진 거리를 소행성 머리 위 라벨에 표시합니다.
        labels[i].text = f"{distance:.2f} km"
        
        # 3. 현재 계산된 거리가 기존 최소 거리보다 작다면 최소값으로 갱신합니다.
        if distance < min_dist:
            min_dist = distance
            closest_index = i
            
        # 모든 소행성을 빨간색으로 초기화 (이후에 가장 가까운 것만 바꿈)
        ast.color = color.red

    # 4. 가장 가까운 소행성을 찾았다면 녹색으로 칠하고 레이저 선을 연결합니다.
    if closest_index != -1:
        closest = asteroids[closest_index]
        closest.color = color.green
        laser.clear() # 이전 레이저 선을 지우고
        laser.append(my_ship.pos) # 내 우주선에서 출발하여
        laser.append(closest.pos) # 타겟에 도착하게 연결합니다.

        # 각 축으로 한 번씩 이동하는 직각 꺾은선 경로를 구성합니다.
        x_corner = vec(closest.pos.x, my_ship.pos.y, my_ship.pos.z)
        xy_corner = vec(closest.pos.x, closest.pos.y, my_ship.pos.z)
        x_leg.modify(0, pos=my_ship.pos)
        x_leg.modify(1, pos=x_corner)
        y_leg.modify(0, pos=x_corner)
        y_leg.modify(1, pos=xy_corner)
        z_leg.modify(0, pos=xy_corner)
        z_leg.modify(1, pos=closest.pos)

        dx = closest.pos.x - my_ship.pos.x
        dy = closest.pos.y - my_ship.pos.y
        dz = closest.pos.z - my_ship.pos.z
        leg_labels[0].pos = midpoint(my_ship.pos, x_corner)
        leg_labels[1].pos = midpoint(x_corner, xy_corner)
        leg_labels[2].pos = midpoint(xy_corner, closest.pos)
        leg_labels[0].text = f"dx = {abs(dx):.2f}"
        leg_labels[1].text = f"dy = {abs(dy):.2f}"
        leg_labels[2].text = f"dz = {abs(dz):.2f}"
        formula_text.text = (
            f"가장 가까운 소행성: d = {min_dist:.2f} km\n"
            f"d² = dx² + dy² + dz² = {dx:.2f}² + {dy:.2f}² + {dz:.2f}²\n"
        )