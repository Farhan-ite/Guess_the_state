
import pandas as pd
from turtle import Turtle, Screen

img = "blank_states_img.gif"
screen = Screen()
turtle = Turtle()
screen.title("Guess the states")
screen.addshape(img)
turtle.shape(img)

states_data = pd.read_csv("50_states.csv")
all_states = states_data["state"].tolist()
guessed_states = []


while len(guessed_states) <50:
    answer = screen.textinput(title=f"Guess the states {len(guessed_states)}/50",
                              prompt="What's another state?").title()
    if answer == "Exit":
        missing_states = [state for state in all_states if state not in guessed_states]
        new_data = pd.DataFrame(missing_states)
        new_data.to_csv("states_to_learn.csv")
        break

    if answer in all_states:
        guessed_states.append(answer)
        t = Turtle()
        t.hideturtle()
        t.penup()
        match_state = states_data[states_data["state"] == answer]
        t.goto(match_state.x.item(), match_state.y.item())
        t.write(answer, align="center", font=("Arial", 8, "bold"))



screen.exitonclick()