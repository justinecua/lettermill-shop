from django.http import FileResponse
from rest_framework.response import Response

from account.auth import PublicView, SignedInView

from . import queries


class GetFonts(PublicView):
    def post(self, request):
        return Response(queries.get_fonts())


class Dashboard(SignedInView):
    def post(self, request):
        return Response(queries.get_dashboard())


class SaveBundle(SignedInView):
    def post(self, request):
        return Response(queries.save_bundle(request.data))


class FileView(SignedInView):
    def send(self, data):
        if "error" in data:
            return Response(data)
        return FileResponse(
            data["path"].open("rb"),
            as_attachment=True,
            filename=data["name"],
            content_type=data["content_type"],
        )


class FontFile(FileView):
    def post(self, request):
        return self.send(queries.get_font_file(request.data))


class BundleFile(FileView):
    def post(self, request):
        return self.send(queries.get_bundle_file())
