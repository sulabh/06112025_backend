import os
import django
import openpyxl

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blogapp.settings')
django.setup()

from blog.models import Parameter, Quiz, Option, OptionParameterValue

# Load the workbook
wb = openpyxl.load_workbook('data.xlsx')

print("Starting data upload...")

# 1. Upload Parameters
if 'Parameters' in wb.sheetnames:
    sheet = wb['Parameters']
    for row in sheet.iter_rows(min_row=2, values_only=True):  # Skip header
        serial_number, parameter_code, parameter_label = row
        if parameter_code:  # Skip empty rows
            Parameter.objects.get_or_create(
                parameter_code=parameter_code,
                defaults={'serial_number': serial_number, 'parameter_label': parameter_label}
            )
    print("Parameters uploaded.")

# 2. Upload Quizzes
if 'Quizzes' in wb.sheetnames:
    sheet = wb['Quizzes']
    for row in sheet.iter_rows(min_row=2, values_only=True):
        serial_number, question = row
        if question:
            Quiz.objects.get_or_create(
                serial_number=serial_number,
                defaults={'question': question}
            )
    print("Quizzes uploaded.")

# 3. Upload Options
if 'Options' in wb.sheetnames:
    sheet = wb['Options']
    for row in sheet.iter_rows(min_row=2, values_only=True):
        quiz_serial_number, order, text = row
        if text:
            try:
                quiz = Quiz.objects.get(serial_number=quiz_serial_number)
                Option.objects.get_or_create(
                    quiz=quiz,
                    order=order,
                    defaults={'text': text}
                )
            except Quiz.DoesNotExist:
                print(f"Warning: Quiz with serial_number {quiz_serial_number} not found for option.")
    print("Options uploaded.")

# 4. Upload OptionParameterValues
if 'OptionParameterValues' in wb.sheetnames:
    sheet = wb['OptionParameterValues']
    for row in sheet.iter_rows(min_row=2, values_only=True):
        quiz_serial_number, option_order, parameter_code, value = row
        if value is not None:
            try:
                quiz = Quiz.objects.get(serial_number=quiz_serial_number)
                option = Option.objects.get(quiz=quiz, order=option_order)
                parameter = Parameter.objects.get(parameter_code=parameter_code)
                OptionParameterValue.objects.get_or_create(
                    option=option,
                    parameter=parameter,
                    defaults={'value': value}
                )
            except (Quiz.DoesNotExist, Option.DoesNotExist, Parameter.DoesNotExist) as e:
                print(f"Warning: {e} for value {value}.")
    print("OptionParameterValues uploaded.")

print("Data upload complete!")