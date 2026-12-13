import pandas as pd
import streamlit as st
from grammar import parse_game_code
from interpreter import GameInterpreter

st.set_page_config(page_title="GameDev DSL Playground", layout="wide")
st.title("🕹️ GameDev DSL Engine & Compiler")

DEFAULT_GAME_SCRIPT = """ENTITY Player AT (10, 20) {
    HP = 100
    SPEED = 5
    SPRITE = "hero.png"
}

ENTITY Goblin AT (15, 20) {
    HP = 30
}

MOVE Player RIGHT 5
MOVE Player DOWN 2"""

col_editor, col_runtime = st.columns([1, 1])

with col_editor:
    st.subheader("1. Game DSL Script")
    user_script = st.text_area(
        label="Write Game Logic:",
        value=DEFAULT_GAME_SCRIPT,
        height=350
    )
    run_btn = st.button("Compile & Run World!", type="primary")

with col_runtime:
    st.subheader("2. Game World & Output")

    if run_btn or (user_script and user_script.strip()):
        status, result = parse_game_code(user_script)

        if status == "SUCCESS":
            ast = result

            try:
                interpreter = GameInterpreter()
                logs, entities_dict = interpreter.execute(ast)

                st.success("Compilation Successful!")

                if entities_dict:
                    st.subheader("🗺️ Live 2D World Map")
                    
                    # Format dictionary into a DataFrame for Streamlit scatter chart
                    plot_data = []
                    for name, data in entities_dict.items():
                        plot_data.append({"Entity": name, "x": data["x"], "y": data["y"]})
                    
                    df = pd.DataFrame(plot_data)
                    st.scatter_chart(df, x="x", y="y", color="Entity")

                st.text_area("Action Logs:", value="\n".join(logs), height=150)

                with st.expander("View Generated AST"):
                    st.json(ast)

            except Exception as e:
                st.error(f"Error occurred while executing game logic: {e}")
                
        else:
            st.error(f"Syntax Error:\n{result}")