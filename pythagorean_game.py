from vpython import *
import math
import random

scene = canvas(
    title="피타고라스 정리 학습 게임",
    width=900,
    height=650,
    background=vec(0.06, 0.08, 0.12),
)
scene.center = vec(4, 3, 0)
scene.range = 10

score = 0
question_number = 0
current_question = {}


def input_changed(event):
    pass


def button_clicked(event):
    pass


submit_handler = button_clicked
new_question_handler = button_clicked


def dispatch_submit(event):
    submit_handler(event)


def dispatch_new_question(event):
    new_question_handler(event)

# 화면에 문제와 점수를 표시할 영역
scene.append_to_caption("\n")
score_text = wtext(text="점수: 0 / 0")
scene.append_to_caption("\n\n")
question_text = wtext(text="시작 버튼을 눌러 문제를 시작하세요.")
scene.append_to_caption("\n\n")
answer_input = winput(width=100, text="", bind=input_changed)
submit_button = button(text="정답 확인", disabled=True, bind=dispatch_submit)
scene.append_to_caption("  ")
new_button = button(text="새 문제", bind=dispatch_new_question)
feedback_text = wtext(text="")
scene.append_to_caption("\n\n")

# 도형을 다시 그릴 때 사용하는 객체 목록
figure_objects = []


def clear_figure():
    for figure_object in figure_objects:
        figure_object.visible = False
    figure_objects.clear()


def midpoint(first, second):
    return (first + second) / 2


def polygon(points, line_color, line_radius=0.06):
    shape = curve(
        pos=points + [points[0]],
        color=line_color,
        radius=line_radius,
    )
    figure_objects.append(shape)
    return shape


def add_label(position, text, text_color=color.white, height=16):
    text_label = label(
        pos=position,
        text=text,
        color=text_color,
        box=False,
        opacity=0,
        height=height,
    )
    figure_objects.append(text_label)
    return text_label


def draw_square(points, square_color):
    square = polygon(points, square_color, 0.04)
    square.opacity = 0.35
    return square


def draw_triangle(question):
    clear_figure()

    leg_a = question["a"]
    leg_b = question["b"]
    hypotenuse = question["c"]
    missing = question["missing"]
    scale = 0.9

    point_a = vec(0, 0, 0)
    point_b = vec(leg_a * scale, 0, 0)
    point_c = vec(leg_a * scale, leg_b * scale, 0)

    # 직각삼각형 본체와 직각 표시
    polygon([point_a, point_b, point_c], color.white, 0.11)
    polygon(
        [point_b + vec(0.18, 0, 0), point_b + vec(0.18, 0.18, 0), point_b + vec(0, 0.18, 0)],
        color.yellow,
        0.04,
    )

    # 두 직각변에 세운 제곱 도형
    draw_square(
        [point_a, point_b, point_b + vec(0, -leg_a * scale, 0), point_a + vec(0, -leg_a * scale, 0)],
        color.red,
    )
    draw_square(
        [point_b, point_c, point_c + vec(leg_b * scale, 0, 0), point_b + vec(leg_b * scale, 0, 0)],
        color.green,
    )

    # 빗변 제곱은 교육용으로 점선 대신 외곽선과 면적식을 강조
    hypotenuse_square = draw_square(
        [point_a, point_c, point_c + vec(-leg_b * scale, leg_a * scale, 0), point_a + vec(-leg_b * scale, leg_a * scale, 0)],
        color.blue,
    )
    hypotenuse_square.visible = True

    add_label(point_a + vec(-0.35, -0.35, 0), "A")
    add_label(point_b + vec(0.2, -0.35, 0), "B")
    add_label(point_c + vec(0.2, 0.25, 0), "C")

    if missing == "a":
        side_a_text = "a = ?"
    else:
        side_a_text = f"a = {leg_a}"
    if missing == "b":
        side_b_text = "b = ?"
    else:
        side_b_text = f"b = {leg_b}"
    if missing == "c":
        side_c_text = "c = ?"
    else:
        side_c_text = f"c = {hypotenuse}"

    add_label(midpoint(point_a, point_b) + vec(0, -0.55, 0), side_a_text, color.red)
    add_label(midpoint(point_b, point_c) + vec(0.55, 0, 0), side_b_text, color.green)
    add_label(midpoint(point_a, point_c) + vec(-0.55, 0.35, 0), side_c_text, color.blue)

    add_label(vec(5.8, 7.2, 0), "빨강: a²    초록: b²    파랑: c²", color.white, 15)
    add_label(vec(5.8, 6.6, 0), "직각변 제곱의 합 = 빗변 제곱", color.yellow, 15)


def make_question():
    global current_question, question_number

    triples = [(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17), (7, 24, 25)]
    leg_a, leg_b, hypotenuse = random.choice(triples)
    missing = random.choice(("a", "b", "c"))
    values = {"a": leg_a, "b": leg_b, "c": hypotenuse}

    current_question = {
        "a": leg_a,
        "b": leg_b,
        "c": hypotenuse,
        "missing": missing,
        "answer": values[missing],
    }
    question_number += 1
    draw_triangle(current_question)
    question_text.text = (
        f"문제 {question_number}: {missing}의 길이를 구하세요. "
        "피타고라스 정리: a² + b² = c²"
    )
    answer_input.text = ""
    feedback_text.text = ""
    submit_button.disabled = False


def check_answer(event):
    global score

    if not current_question:
        return

    try:
        user_answer = float(answer_input.text.strip())
    except ValueError:
        feedback_text.text = " 숫자로 입력하세요."
        feedback_text.color = color.orange
        return

    correct_answer = current_question["answer"]
    if math.isclose(user_answer, correct_answer, abs_tol=0.001):
        score += 1
        feedback_text.text = f" 정답입니다! {current_question['missing']} = {correct_answer}"
        feedback_text.color = color.green
    else:
        feedback_text.text = (
            f" 아쉽습니다. 정답은 {correct_answer}입니다. "
            f"{current_question['a']}² + {current_question['b']}² = {current_question['c']}²"
        )
        feedback_text.color = color.red

    score_text.text = f"점수: {score} / {question_number}"
    submit_button.disabled = True


submit_handler = check_answer
new_question_handler = lambda event: make_question()

scene.append_to_caption("\n힌트: a와 b는 직각을 이루는 두 변이고, c는 항상 가장 긴 빗변입니다.\n")

make_question()

while True:
    rate(30)
