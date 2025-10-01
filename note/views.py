from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import Note
from .serializers import NoteSerializer


class ListNoteAPIView(APIView):
    def get(self, request, *args, **kwargs):
        notes = Note.objects.all()
        serializer = NoteSerializer(notes, many=True)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        serializer = NoteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DetailNoteAPIView(APIView):
    def get(self, request, note_id, *args, **kwargs):
        note = get_object_or_404(Note, pk=note_id)
        serializer = NoteSerializer(note)
        return Response(serializer.data)

    def put(self, request, note_id, *args, **kwargs):
        note = get_object_or_404(Note, pk=note_id)
        serializer = NoteSerializer(instance=note, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, note_id, *args, **kwargs):
        note = get_object_or_404(Note, pk=note_id)
        note.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)