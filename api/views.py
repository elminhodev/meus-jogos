import json
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .models import Jogo

CAMPOS = ['titulo', 'plataforma', 'nota']


def para_dict(j):
    return {
        'id': j.id,
        'titulo': j.titulo,
        'plataforma': j.plataforma,
        'nota': j.nota,
        'zerado': j.zerado,
    }


def ler_dados(request):
    """Devolve (dados, erro). Se erro != None, ele é uma JsonResponse 400."""
    try:
        dados = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return None, JsonResponse({'erro': 'JSON inválido'}, status=400)

    if not isinstance(dados, dict):
        return None, JsonResponse({'erro': 'JSON inválido'}, status=400)

    faltando = [c for c in CAMPOS if dados.get(c) in (None, '')]
    if faltando:
        msg = 'Campos obrigatórios faltando: ' + ', '.join(faltando)
        return None, JsonResponse({'erro': msg}, status=400)

    try:
        dados['nota'] = int(dados['nota'])
    except (ValueError, TypeError):
        return None, JsonResponse({'erro': 'A nota deve ser um número'}, status=400)

    return dados, None


def pagina(request):
    return render(request, 'index.html')


@csrf_exempt
def jogos(request):
    if request.method == 'GET':
        return JsonResponse([para_dict(j) for j in Jogo.objects.all()], safe=False)

    if request.method == 'POST':
        dados, erro = ler_dados(request)
        if erro:
            return erro
        jogo = Jogo.objects.create(
            titulo=dados['titulo'],
            plataforma=dados['plataforma'],
            nota=dados['nota'],
            zerado=bool(dados.get('zerado', False)),
        )
        return JsonResponse(para_dict(jogo), status=201)

    return JsonResponse({'erro': 'Método não permitido'}, status=405)


@csrf_exempt
def jogo_detalhe(request, id):
    try:
        jogo = Jogo.objects.get(id=id)
    except Jogo.DoesNotExist:
        return JsonResponse({'erro': 'Jogo não encontrado'}, status=404)

    if request.method == 'GET':
        return JsonResponse(para_dict(jogo))

    if request.method == 'PUT':
        dados, erro = ler_dados(request)
        if erro:
            return erro
        jogo.titulo = dados['titulo']
        jogo.plataforma = dados['plataforma']
        jogo.nota = dados['nota']
        jogo.zerado = bool(dados.get('zerado', jogo.zerado))
        jogo.save()
        return JsonResponse(para_dict(jogo))

    if request.method == 'DELETE':
        jogo.delete()
        return HttpResponse(status=204)

    return JsonResponse({'erro': 'Método não permitido'}, status=405)
