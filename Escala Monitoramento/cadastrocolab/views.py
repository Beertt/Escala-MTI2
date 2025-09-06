from django.shortcuts import render, get_object_or_404
from django.contrib import messages
from django.shortcuts import render, redirect
from .models import Usuarios, EscalaMarcacao
from datetime import datetime, timedelta
from django.views.decorators.http import require_POST
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

def interface(request):
    return render(request, 'usuarios/interface.html')


from datetime import date, timedelta
from .models import Usuarios, EscalaMarcacao

# Função auxiliar para gerar padrão semanal
def gerar_padrao(padrao):
    if padrao == "noturno_um":
        # Ciclo exato conforme você descreveu
        return [
            "T", "T", "T", "T", "T", "T", "F",  # Semana 1
            "F", "T", "T", "T", "F", "F", "T",  # Semana 2
            "T", "T", "T", "T", "T", "F", "F"   # Semana 3
        ]
    elif padrao == "noturno_dois":
        return [
            "T", "T", "T", "T", "T", "F", "F",  # Semana 1
            "T", "T", "T", "T", "T", "T", "F",  # Semana 2
            "F", "T", "T", "T", "F", "F", "T"   # Semana 3
        ]
    elif padrao == "noturno_tres":
        return [
            "F", "T", "T", "T", "F", "F", "T",  # Semana 1
            "T", "T", "T", "T", "T", "F", "F",  # Semana 2
            "T", "T", "T", "T", "T", "T", "F"   # Semana 3
        ]
    elif padrao == "padrao_mariana":
        return [
            "T", "T", "T", "T", "F", "T", "T", # Semana 1
            "F", "T", "T", "T", "T", "F", "F", # Semana 2
            "T", "T", "T", "T", "F", "T", "T", # Semana 3
            "F", "T", "T", "T", "T", "F", "F", # Semana 4
            "T", "T", "T", "T", "T", "F", "F", # Semana 5
            "T", "T", "T", "T", "T", "F", "F", # Semana 6
            "T", "T", "T", "T", "T", "F", "F"  # Semana 7
        ]
    elif padrao == "padrao_jean":
        return [
            "T", "T", "T", "T", "T", "F", "F",  # Semana 1
            "T", "T", "T", "T", "F", "T", "T",  # Semana 2
            "F", "T", "T", "T", "T", "F", "F",  # Semana 3
            "T", "T", "T", "T", "F", "T", "T",  # Semana 4
            "F", "T", "T", "T", "T", "F", "F",  # Semana 5
            "T", "T", "T", "T", "T", "F", "F",  # Semana 6
            "T", "T", "T", "T", "T", "F", "F"   # Semana 7
        ]
    elif padrao == "padrao_luyne":
        return [
            "T", "T", "T", "T", "T", "F", "F",  # Semana 1
            "T", "T", "T", "T", "T", "F", "F",  # Semana 2
            "T", "T", "T", "T", "F", "T", "T",  # Semana 3
            "F", "T", "T", "T", "T", "F", "F",  # Semana 4
            "T", "T", "T", "T", "F", "T", "T",  # Semana 5
            "F", "T", "T", "T", "T", "F", "F",  # Semana 6
            "T", "T", "T", "T", "T", "F", "F"   # Semana 7
        ]
    elif padrao == "padrao_william":
        return [
            "F", "T", "T", "T", "T", "F", "F",  # Semana 1
            "T", "T", "T", "T", "T", "F", "F",  # Semana 2
            "T", "T", "T", "T", "T", "F", "F",  # Semana 3
            "T", "T", "T", "T", "T", "F", "F",  # Semana 4
            "T", "T", "T", "T", "F", "T", "T",  # Semana 5
            "F", "T", "T", "T", "T", "F", "F",  # Semana 6
            "T", "T", "T", "T", "F", "T", "T"   # Semana 7
        ]
    elif padrao == "padrao_victor":
        return [
            "T", "T", "T", "T", "F", "T", "T",  # Semana 1
            "F", "T", "T", "T", "T", "F", "F",  # Semana 2
            "T", "T", "T", "T", "T", "F", "F",  # Semana 3
            "T", "T", "T", "T", "T", "F", "F",  # Semana 4
            "T", "T", "T", "T", "T", "F", "F",  # Semana 5
            "T", "T", "T", "T", "F", "T", "T",  # Semana 6
            "F", "T", "T", "T", "T", "F", "F"   # Semana 7
        ]
    elif padrao == "padrao_jussana":
        return [
            "F", "T", "T", "T", "T", "F", "F",  # Semana 1
            "T", "T", "T", "T", "F", "T", "T",  # Semana 2
            "F", "T", "T", "T", "T", "F", "F",  # Semana 3
            "T", "T", "T", "T", "T", "F", "F",  # Semana 4
            "T", "T", "T", "T", "T", "F", "F",  # Semana 5
            "T", "T", "T", "T", "T", "F", "F",  # Semana 6
            "T", "T", "T", "T", "F", "T", "T"   # Semana 7
        ]
    return []

def cadastrar_usuario(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        turno = request.POST.get('turno')
        horario = request.POST.get('horario')
        padrao = request.POST.get('padrao')

        if Usuarios.objects.filter(email=email).exists():
            messages.error(request, "Este e-mail já está cadastrado.")
        else:
            if turno == 'noite':
                horario = "18:00-02:30"
            elif turno == 'madrugada':
                horario = "23:30-08:03"

            new_usuario = Usuarios(nome=nome, email=email, turno=turno, horario=horario, padrao=padrao)
            new_usuario.save()

            dias_padrao = gerar_padrao(padrao) or ["T"] * 7
            ciclo = len(dias_padrao)

            # Data de referência fixa: primeira segunda-feira do ano
            ano_atual = datetime.today().year
            primeira_segunda = datetime(ano_atual, 1, 1).date()
            if primeira_segunda.weekday() != 0:  # Se não for segunda, avança até a próxima segunda
                primeira_segunda += timedelta(days=(7 - primeira_segunda.weekday()))

            # Preencher 120 dias para trás e 120 dias para frente
            for i in range(-120, 121):
                dia = datetime.today().date() + timedelta(days=i)
                # Ignora datas com marcação FE/BH/L/TR/AT
                marcacao_existente = EscalaMarcacao.objects.filter(usuario=new_usuario, data=dia).first()
                if not marcacao_existente:
                    # Calcula índice do padrão baseado na primeira segunda
                    dias_desde_ref = (dia - primeira_segunda).days
                    index = dias_desde_ref % ciclo
                    status = dias_padrao[index]
                    EscalaMarcacao.objects.create(usuario=new_usuario, data=dia, status=status)

            messages.success(request, "Usuário cadastrado com sucesso e escala gerada!")
            return redirect('listar_usuarios')

    return render(request, 'usuarios/cadastro_usuario.html')


def listar_usuarios(request):
    sucesso = False
    if request.method == 'POST':
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        turno = request.POST.get('turno')
        if Usuarios.objects.filter(email=email).exists():
            messages.error(request, "Este e-mail já está cadastrado.")
        else:
            new_usuario = Usuarios(nome=nome, email=email, turno=turno)
            new_usuario.save()
            sucesso = True

    usuarios = list(Usuarios.objects.all())
    ordem_turnos = {'diurno': 0, 'noite': 1, 'madrugada': 2}
    ordem_horarios_diurno = {'07:00-16:00': 0, '08:00-17:00': 1, '09:00-18:00': 2, '10:00-19:00': 3}

    def chave_ordenacao(usuario):
        turno = ordem_turnos.get(usuario.turno, 99)
        if usuario.turno == 'diurno':
            horario = ordem_horarios_diurno.get(usuario.horario, 99)
        else:
            horario = 99
        return (turno, horario, usuario.nome)

    usuarios_ordenados = sorted(usuarios, key=chave_ordenacao)
    return render(request, 'usuarios/usuarios.html', {'usuarios': usuarios_ordenados, 'sucesso': sucesso})

def remover_usuarios(request, id):
    usuario = get_object_or_404(Usuarios, id_usuario=id)
    usuario.delete()
    return redirect('listar_usuarios')

@require_POST
def alterar_ativo(request, id):
    usuario = get_object_or_404(Usuarios, id_usuario=id)
    usuario.ativo = 'ativo' in request.POST
    usuario.save()
    return redirect('listar_usuarios')

def editar_usuario(request, id):
    usuario = get_object_or_404(Usuarios, id_usuario=id)
    if request.method == 'POST':
        usuario.nome = request.POST.get('nome')
        usuario.email = request.POST.get('email')
        usuario.turno = request.POST.get('turno')

        if usuario.turno == 'diurno':
            horario = request.POST.get('horario', '')
            usuario.horario = horario if horario else usuario.horario
        elif usuario.turno == 'madrugada':
            usuario.horario = '23:30-08:03'
        elif usuario.turno == 'noite':
            usuario.horario = '18:00-02:30'
        else:
            usuario.horario = ''

        usuario.ativo = 'ativo' in request.POST or request.POST.get('ativo') == 'true'
        usuario.save()
        messages.success(request, "Usuário atualizado com sucesso!")
        return redirect('listar_usuarios')
    return redirect('listar_usuarios')

def gerar_datas():
    lista_datas = []
    hoje = datetime.today()
    dias_para_segunda = hoje.weekday()
    segunda = hoje - timedelta(days=dias_para_segunda)
    dias_pt = ['Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb', 'Dom']

    for i in range(-120, 121):
        dia = segunda + timedelta(days=i)
        lista_datas.append((dias_pt[dia.weekday()], dia.strftime('%d/%m/%Y')))
    return lista_datas

def escala(request):
    usuarios = list(Usuarios.objects.filter(ativo=True))
    datas = gerar_datas()
    hoje_str = datetime.today().strftime('%d/%m/%Y')
    datas_obj = [datetime.strptime(d[1], '%d/%m/%Y').date() for d in datas]

    # Buscar todas as marcações existentes
    marcacoes_qs = EscalaMarcacao.objects.filter(usuario__in=usuarios, data__in=datas_obj)
    marcacoes_dict = {f"{m.usuario.id_usuario}-{m.data.strftime('%d/%m/%Y')}": m.status for m in marcacoes_qs}

    # Preencher T/F automático apenas nos dias vazios, respeitando início na segunda-feira
    hoje = datetime.today().date()
    dias_para_segunda = hoje.weekday()
    segunda = hoje - timedelta(days=dias_para_segunda)

    for usuario in usuarios:
        if usuario.padrao:
            padrao = gerar_padrao(usuario.padrao)
            ciclo = len(padrao)

            for _, data_str in datas:
                key = f"{usuario.id_usuario}-{data_str}"
                if key not in marcacoes_dict:
                    dia_obj = datetime.strptime(data_str, '%d/%m/%Y').date()
                    # Calcula o índice do padrão baseado na posição em relação à segunda-feira
                    index_no_padrao = ((dia_obj - segunda).days) % ciclo
                    marcacoes_dict[key] = padrao[index_no_padrao]

    # Ordenação dos usuários
    ordem_turnos = {'diurno': 0, 'noite': 1, 'madrugada': 2}
    ordem_horarios_diurno = {'07:00-16:00': 0, '08:00-17:00': 1, '09:00-18:00': 2, '10:00-19:00': 3}

    def chave_ordenacao(usuario):
        turno = ordem_turnos.get(usuario.turno, 99)
        horario = ordem_horarios_diurno.get(usuario.horario, 99) if usuario.turno == 'diurno' else 99
        return (turno, horario, usuario.nome)

    usuarios_ordenados = sorted(usuarios, key=chave_ordenacao)

    return render(request, 'usuarios/escala_completa.html', {
        'usuarios': usuarios_ordenados,
        'datas': datas,
        'hoje': hoje_str,
        'marcacoes': marcacoes_dict
    })

@csrf_exempt
def salvar_marcacao(request):
    """
    Salva um status específico (FE, BH, L, TR, AT, T, F) apenas na data selecionada.
    ⚠️ Não propaga FE/BH/etc para outros meses.
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            usuario_id = data.get('usuario_id')
            data_str = data.get('data')
            status = data.get('status')
            data_obj = datetime.strptime(data_str, '%d/%m/%Y').date()
            usuario = Usuarios.objects.get(id_usuario=usuario_id)

            if status not in ['T','F','FE','BH','L','TR','AT','']:
                return JsonResponse({'success': False, 'error': 'Status inválido'})

            if status == '':
                EscalaMarcacao.objects.filter(usuario=usuario, data=data_obj).delete()
            else:
                # Atualiza ou cria somente para a data selecionada
                EscalaMarcacao.objects.update_or_create(usuario=usuario, data=data_obj, defaults={'status': status})

            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    return JsonResponse({'success': False, 'error': 'Método não permitido'})