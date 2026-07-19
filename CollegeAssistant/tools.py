from langchain_core.tools import tool


@tool
def attendance_calculator(total_classes: int,
                          attended_classes: int):
    """
    Calculates attendance percentage and exam eligibility.
    """

    percentage = (attended_classes / total_classes) * 100

    if percentage >= 75:
        status = "Eligible for Exam"
    else:
        status = "Not Eligible for Exam"

    return f"""
Attendance Percentage: {percentage:.2f}%
Status: {status}
"""


@tool
def result_calculator(
    mark1: int,
    mark2: int,
    mark3: int,
    mark4: int,
    mark5: int
):
    """
    Calculates average marks,
    grade and pass/fail status.
    """

    average = (
        mark1+mark2+mark3+mark4+mark5
    ) / 5

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    else:
        grade = "D"

    status = (
        "Pass"
        if average >= 50
        else "Fail"
    )

    return f"""
Average Marks: {average:.2f}
Grade: {grade}
Status: {status}
"""


@tool
def fee_balance_calculator(
    total_fee: float,
    amount_paid: float
):
    """
    Calculates pending fee amount.
    """

    pending = total_fee - amount_paid

    return f"Pending Fee: ₹{pending}"


@tool
def library_fine_calculator(
    delayed_days: int
):
    """
    Calculates library fine.
    """

    fine = delayed_days * 5

    return f"Fine Amount: ₹{fine}"


@tool
def hostel_fee_calculator(
    monthly_fee: float,
    months_stayed: int
):
    """
    Calculates hostel fee.
    """

    total = monthly_fee * months_stayed

    return f"Hostel Fee: ₹{total}"
