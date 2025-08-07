# from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import studentSerializer
from .models import student
# from rest_framework.decorators import api_view


class edutrackview3(APIView):
    def post(self, request):
        # Accepts JSON body: {"roll": 123}
        serializer=studentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save() 
            return Response({"message": "student data saved successfully"}, status=201)        
        # data=request.data
        # roll = request.data.get('roll')
        # return Response({'roll': roll})
        return  Response(serializer.errors, status=400)


    def put(self, request):
        # Accepts JSON body: {"roll": 123}
        roll = request.data.get('roll')
        if roll:
            try:
                student_obj = student.objects.get(roll=roll)
                serializer = studentSerializer(student_obj, data=request.data)
                if serializer.is_valid():
                    serializer.save()
                    return Response({"message": "student data updated successfully"}, status=200)
                return Response(serializer.errors, status=400)
            except Exception as e:
                return Response({"error": str(e)}, status=404)
                
        else:
            return Response({"error": "Roll number is required"}, status=400)

class getallview(APIView):
    def get(self, request):
        # Logic to retrieve student data
        # For example, you can return all students or filter by some criteria
        students = student.objects.all()  # Assuming 'student' is your model name
        serializer = studentSerializer(students, many=True)
        return Response(serializer.data, status=200)
    
class getone(APIView):
    def get(self,request):
        roll=request.GET.get("roll")
        if roll:
            try:
                student_obj = student.objects.get(roll=roll)
                serializer = studentSerializer(student_obj)
                return Response(serializer.data, status=200)
            except Exception as e:
                return Response({"error": str(e)})
        else:
            return Response({"error": "student roll not found"})
        


class getbyname(APIView):
    def get(self, request):
        name = request.GET.get("name")
        if name:
            students = student.objects.filter(name__icontains=name)
            serializer = studentSerializer(students, many=True)
            return Response(serializer.data, status=200)
        else:
            return Response({"error": "Name parameter is required"}, status=400)
        

class getbyaddress(APIView):
    def get(self, request):
        address = request.GET.get("address")
        if address:
            students = student.objects.filter(address__icontains=address)
            serializer = studentSerializer(students, many=True)
            return Response(serializer.data, status=200)
        else:
            return Response({"error": "Address parameter is required"}, status=400)


class namestartwith(APIView):
    def get(self, request):
        name_start = request.GET.get("name_start")
        if name_start:
            students = student.objects.filter(name__istartswith=name_start)
            serializer = studentSerializer(students, many=True)
            return Response(serializer.data, status=200)
        else:
            return Response({"error": "Name start parameter is required"}, status=400)   




class topper(APIView):
    def get(self, request):
        # Assuming 'marks' is a field in your student model
        try:
            top_student = student.objects.order_by('-marks').first()
            if top_student:
                serializer = studentSerializer(top_student)
                return Response(serializer.data, status=200)
            else:
                return Response({"message": "No students found"}, status=404)
        except Exception as e:
            return Response({"error": str(e)}, status=500)     



class countview(APIView):
    def get(self, request):
        try:
            student_count = student.objects.count()
            return Response({"count": student_count}, status=200)
        except Exception as e:
            return Response({"error": str(e)}, status=500)
        
class greaterthanview(APIView):
    def get(self, request):
        marks = request.GET.get("marks")
        if marks:
            try:
                students = student.objects.filter(marks__gt=marks)
                serializer = studentSerializer(students, many=True)
                return Response(serializer.data, status=200)
            except Exception as e:
                return Response({"error": str(e)}, status=500)
        else:
            return Response({"error": "Marks parameter is required"}, status=400)
        
class lessthanview(APIView):
    def get(self, request):
        marks = request.GET.get("marks")
        if marks:
            try:
                students = student.objects.filter(marks__lt=marks)
                serializer = studentSerializer(students, many=True)
                return Response(serializer.data, status=200)
            except Exception as e:
                return Response({"error": str(e)}, status=500)
        else:
            return Response({"error": "Marks parameter is required"}, status=400)





class deleteview(APIView):
    def delete(self,request):
        roll=request.GET.get("roll")
        if roll:
            try:
                student=student.object.get(roll=roll)
                student.delete()
                return Responce({"message": "Student deleted successfully"}, status=204 )
            except Exception as e:
                return Response({"error": str(e)}, status=404)
        else:
            return Response({"error": "Roll number is required"}, status=400)        












# # Create your views here.
# class edutrackview(APIView):
#     def get(self,request,roll):
#         return Response({'roll': roll})

# class edutrackview2(APIView):
#     def get(self,request):
#         roll = request.GET.get('roll')
#         return Response({'roll_from_query': roll})
    
# @api_view(['GET'])
# def edutrackview(request, roll):
#     return Response({'roll': roll})

# @api_view(['GET'])
# def edutrackview2(request):
#     roll = request.GET.get('roll')
#     return Response({'roll_from_query': roll})

# @api_view(['POST'])
# def edutrackview3(request):
#     # Accepts JSON body: {"roll": 123}
#     roll = request.data.get('roll')
#     return Response({'roll': roll})