class AuthAPI:

    def __init__(self, request_context):
        self.request_context = request_context

    def login(self, username, password):
        response = self.request_context.post("/api/ecom/auth/login",data={"userEmail": username,"userPassword": password})
        return response