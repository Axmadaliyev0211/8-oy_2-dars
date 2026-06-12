from django.forms import model_to_dict
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework import status

from .models import Course, Student

class CourseApiView(APIView):
    def get(self, request, pk: int = None):
        if not pk:
            courses = Course.objects.all()
            courses_list = []
            for course in courses:
                courses_list.append({
                    'id': course.pk,
                    'name': course.name,
                    'description': course.description,
                    'price': course.price,
                    'students': [student.name for student in course.student_set.all()]
                })
            return Response(courses_list)
        else:
            course = Course.objects.get(pk=pk)
            return Response(model_to_dict(course))
        
    
    def post(self, request: Request, pk: int = None):
        if not pk:
            name = request.data.get('name', None)
            if name:
                course = Course.objects.create(name=name)
                return Response(model_to_dict(course), status=status.HTTP_201_CREATED)
            return Response({'message': 'Xato'}, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response({'message': 'Method POST not allowed'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        
        
class StudentApiView(APIView):
    def get(self, request, pk: int = None):
        if not pk:
            students = Student.objects.order_by('-created')
            students_list = []
            for student in students:
                students_list.append({
                    'id': student.pk,
                    'name': student.name,
                    'email': student.email,
                    'phone': student.phone,
                    'age': student.age,
                    'created': student.created,
                    'courses': student.courses.name
                })
            return Response(students_list)
        else:
            student = Student.objects.get(pk=pk)
            return Response(model_to_dict(student))


    def post(self, request: Request, pk: int = None):
        if not pk:
            name = request.data.get('name', None)
            email = request.data.get('email', None)
            phone = request.data.get('phone', None)
            age = request.data.get('age', None)
            course_id = request.data.get('course_id', None)
            if name and email and phone and age and course_id:
                student = Student.objects.create(**request.data)
                return Response(model_to_dict(student), status=status.HTTP_201_CREATED)
            return Response({'message': 'Xato'}, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response({'message': 'Method POST not allowed'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)      