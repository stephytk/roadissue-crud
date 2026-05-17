from django.shortcuts import render

from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework import authentication,permissions
from rest_framework.views import APIView
from rest_framework.response import Response

from tickets.serializers import UserSerializer,RoadIssueSerializer,CommentSerializer

from tickets.permissions import IsOwner


from tickets.models import RoadIssue,User,Comment,Reaction

# Create your views here.

class SignupView(CreateAPIView,ListAPIView):

    serializer_class = UserSerializer

    queryset = User.objects.all()

class RoadIssueCreateListView(CreateAPIView,ListAPIView):

    serializer_class = RoadIssueSerializer

    queryset = RoadIssue.objects.all()

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):

        return serializer.save(reported_by = self.request.user)
    
class RoadIssueRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    serializer_class = RoadIssueSerializer

    queryset = RoadIssue.objects.all()

    authentication_classes = [authentication.BasicAuthentication]

    permission_classes = [IsOwner]

    def perform_create(self, serializer):

        return serializer.save(reported_by = self.request.user)
    
class CommentCreateListView(CreateAPIView,ListAPIView):

    serializer_class = CommentSerializer
    
    queryset = Comment.objects.all()

    authentication_classes =[authentication.TokenAuthentication]

    permission_classes =[permissions.IsAuthenticated]

    def perform_create(self, serializer):
        
        id = self.kwargs.get("pk")

        issue_obj = RoadIssue.objects.get(id=id)

        serializer.save(user =self.request.user,issue =issue_obj)

class CommentRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    serializer_class = CommentSerializer

    queryset = Comment.objects.all()

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes =[IsOwner]

class LikeView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes =[permissions.IsAuthenticated]

    def post(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        issue_obj = RoadIssue.objects.get(id=id)

        user_obj = request.user

        if Reaction.objects.filter(user= user_obj,issue = issue_obj):

            return Response(data={"message":"already reacted..."})

        Reaction.objects.create(issue = issue_obj,user=user_obj)

        return  Response(data={"message":"you reacted to this issue"})





        
        



