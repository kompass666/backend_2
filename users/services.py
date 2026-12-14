from rest_framework.authtoken.models import Token

from users.serializers import UserSerializer


def build_auth_payload(user):
    token, _ = Token.objects.get_or_create(user=user)
    return {"token": token.key, "user": UserSerializer(user).data}
