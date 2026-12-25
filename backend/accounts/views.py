from rest_framework.permissions import IsAuthenticated
from .permissions import IsCompanyAdmin
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import CompanySignupSerializer, InviteUserSerializer



class CompanySignupView(APIView):
    permission_classes = []
    authentication_classes = []

    def post(self, request):
        serializer = CompanySignupSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class InviteUserView(APIView):
    permission_classes = [IsAuthenticated, IsCompanyAdmin]

    def post(self, request):
        serializer = InviteUserSerializer(
            data=request.data,
            context={'request': request}
        )

        if serializer.is_valid():
            user = serializer.save()

            return Response(
                {
                    'message': 'User created successfully!',
                    'username': user.username,
                    'email': user.email,
                    'role': user.profile.role,
                    'company': user.profile.company.name
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
