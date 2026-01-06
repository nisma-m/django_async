# from django.shortcuts import render
# import time
# import asyncio
# from django.http import HttpResponse

# # SYNC VIEW
# def sync_view(request):
#     print("start")
#     time.sleep(5)  # blocking
#     print("quit")
#     return HttpResponse("SYNC: Finished after 5 seconds")

# # ASYNC VIEW
# async def async_view(request):
#     print("START async")
#     await asyncio.sleep(10)
#     print("END async")
#     return HttpResponse("ASYNC: Finished after 5 seconds")
from asgiref.sync import sync_to_async
from django.http import JsonResponse
from .models import User
import asyncio

@sync_to_async(thread_sensitive=True)
def get_users():
    return list(User.objects.values("name", "email"))

async def async_users_view(request):
    print("START async")

    await asyncio.sleep(10)  # non‑blocking

    users = await get_users()

    print("END async")
    return JsonResponse({"users": users})
