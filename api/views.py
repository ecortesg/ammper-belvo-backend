from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework import status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from .belvo import get_institutions, get_institution, get_accounts, get_links, get_transactions, get_account
from .serializers import UserRegisterSerializer



class UserRegister(APIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = UserRegisterSerializer

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response({"message": "Registration successful"},
                            status=status.HTTP_201_CREATED)


class UserLogin(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        user = authenticate(username=email, password=password)
        if user:
            refresh = RefreshToken.for_user(user)
            return Response(
                {
                    "refresh": str(refresh),
                    "access": str(refresh.access_token),
                }
            )
        return Response({"error": "Invalid credentials"},
                        status=status.HTTP_401_UNAUTHORIZED)


class InstitutionListView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        data = get_institutions()
        return Response(data)
    

class InstitutionDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, institution_id):
        data = get_institution(institution_id)
        return Response(data)
    

class LinkListView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        data = get_links()
        return Response(data)


class AccountListView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        institution_name = request.query_params.get("institution_name")
        if not institution_name:
            return Response({"error": "Missing institution_name query parameter"}, status=status.HTTP_400_BAD_REQUEST)
        link_id =request.query_params.get("link_id")
        if not link_id:
            return Response({"error": "Missing link_id query parameter"}, status=status.HTTP_400_BAD_REQUEST)
        data = get_accounts(institution_name, link_id)
        return Response(data)
    

class AccountDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, account_id):
        data = get_account(account_id)
        return Response(data)


class TransactionListView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        account_id = request.query_params.get("account_id")
        if not account_id:
            return Response({"error": "Missing account_id query parameter"}, status=status.HTTP_400_BAD_REQUEST)
        link_id =request.query_params.get("link_id")
        if not link_id:
            return Response({"error": "Missing link_id query parameter"}, status=status.HTTP_400_BAD_REQUEST)
        data = get_transactions(account_id, link_id)
        return Response(data)
