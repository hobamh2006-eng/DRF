from django.http import JsonResponse

def handler404(request,exception):

    messege = ("NOT FOUND")
    response = JsonResponse(data={'messege':messege})
    response.status_code = 404
    return response


def handler500(request,exception):

    messege = ("NOT FOUND mm")
    response = JsonResponse(data={'messege':messege})
    response.status_code = 500
    return response