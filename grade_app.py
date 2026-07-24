import streamlit as st


def mark_to_grade(mark):
    """Convert a mark (0-100) into a letter grade. 90 -> A, 80 -> B, 70 -> C, 60 -> D, anything below 60 -> E"""
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


st.set_page_config(page_title="Grade Calculator", page_icon="🎓")

st.title("🎓 Grade Calculator")
st.write("Enter a mark between **0 and 100** to see the corresponding grade.")

with st.expander("View grading scale"):
    st.table(
        {
            "Mark range": ["90 - 100", "80 - 89", "70 - 79", "60 - 69", "Below 60"],
            "Grade": ["A", "B", "C", "D", "E"],
        }
    )

mark = st.number_input(
    "Enter the mark",
    min_value=None,
    max_value=None,
    value=None,
    step=1,
    format="%d",
    placeholder="Type a mark from 0 to 100...",
)

if mark is None:
    st.info("👆 Please enter a mark to calculate the grade.")
elif mark < 0:
    st.error("⚠️ The mark cannot be below 0. Please enter a value between 0 and 100.")
elif mark > 100:
    st.error("⚠️ The mark cannot be above 100. Please enter a value between 0 and 100.")
else:
    grade = mark_to_grade(mark)
    col1, col2 = st.columns(2)
    col1.metric("Mark entered", f"{int(mark)}")
    col2.metric("Grade", grade)
    st.success(f"A mark of **{int(mark)}** earns a grade of **{grade}**.")
