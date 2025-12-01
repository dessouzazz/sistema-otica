from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import Cliente
from .models import OrdemServico
from django.db.models import Q, Count
from decimal import Decimal, InvalidOperation

def index(request):
    return render(request, 'dashboard.html')

def dashboard(request):

    total_os = OrdemServico.objects.count()
    os_em_andamento = OrdemServico.objects.filter(status="Em Produção").count()
    os_prontas = OrdemServico.objects.filter(status="Pronta").count()
    total_clientes = Cliente.objects.count()

    ordens_recentes = OrdemServico.objects.order_by('-data_criacao')[:5]
    for os in ordens_recentes:
        try:
            if os.valor_total is None:
                os.valor_total = 0
            else:
                os.valor_total = float(os.valor_total)
        except (TypeError, ValueError, InvalidOperation):
            os.valor_total = 0

    total_clientes = Cliente.objects.count()

    context = {
        "total_os": total_os,
        "os_em_andamento": os_em_andamento,
        "os_prontas": os_prontas,
        "total_clientes": total_clientes,
        "ordens_recentes": ordens_recentes
    }
    return render(request, "dashboard.html", context)

def safe_decimal(value):
    try:
        if value in [None, '', ' ']:
            return Decimal('0.00')
        return Decimal(str(value).replace(',', '.'))
    except InvalidOperation:
        return Decimal('0.00')

def cadastrar_cliente(request):

    if request.method == "POST":
        # pega os dados do formulário
        nome = request.POST.get("nome")
        sobrenome = request.POST.get("sobrenome")
        telefone = request.POST.get("telefone")
        email = request.POST.get("email")
        data_nascimento = request.POST.get("data_nascimento")
        cpf = request.POST.get("cpf")
        cep = request.POST.get("cep")
        endereco = request.POST.get("endereco")
        cidade = request.POST.get("cidade")
        estado = request.POST.get("estado")

        # salva no banco
        Cliente.objects.create(
            nome=nome,
            sobrenome=sobrenome,
            telefone=telefone,
            email=email,
            data_nascimento=data_nascimento,
            cpf=cpf,
            cep=cep,
            endereco=endereco,
            cidade=cidade,
            estado=estado
        )

        # depois de salvar, redireciona
        return redirect("todos_clientes")
    
    return render(request, 'cadastrar_cliente.html')

def editar_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)

    if request.method == "POST":
        cliente.nome = request.POST.get("nome")
        cliente.sobrenome = request.POST.get("sobrenome")
        cliente.telefone = request.POST.get("telefone")
        cliente.email = request.POST.get("email")
        cliente.data_nascimento = request.POST.get("data_nascimento")
        cliente.cpf = request.POST.get("cpf")
        cliente.cep = request.POST.get("cep")
        cliente.endereco = request.POST.get("endereco")
        cliente.cidade = request.POST.get("cidade")
        cliente.estado = request.POST.get("estado")

        cliente.save()
        return redirect("todos_clientes")

    return render(request, "cadastrar_cliente.html", {
        "cliente": cliente  # vai preencher os campos do formulário
    })


def excluir_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)
    cliente.delete()
    return redirect("todos_clientes")

def cadastrar_os(request):
    clientes = Cliente.objects.all()

    # Geração automática do número da OS
    ultima_os = OrdemServico.objects.all().order_by('id').last()
    if ultima_os and ultima_os.numero_os.startswith("OS"):
        try:
            proximo_numero = int(ultima_os.numero_os[2:]) + 1
        except ValueError:
            proximo_numero = 1
    else:
        proximo_numero = 1
    numero_os_automatico = f"OS{proximo_numero:05d}"

    if request.method == "POST":

        numero_os = request.POST.get("numero_os") or numero_os_automatico

        cliente_id = request.POST.get("cliente")
        tipo_servico = request.POST.get("tipo_servico")
        data_prevista = request.POST.get("data_prevista")

        # Prescrição
        od_esferico = request.POST.get("od_esferico")
        od_cilindrico = request.POST.get("od_cilindrico")
        od_eixo = request.POST.get("od_eixo")
        od_adicao = request.POST.get("od_adicao")
        oe_esferico = request.POST.get("oe_esferico")
        oe_cilindrico = request.POST.get("oe_cilindrico")
        oe_eixo = request.POST.get("oe_eixo")
        oe_adicao = request.POST.get("oe_adicao")

        # Armação
        armacao_marca = request.POST.get("armacao_marca")
        armacao_modelo = request.POST.get("armacao_modelo")
        armacao_valor = safe_decimal(request.POST.get("armacao_valor"))

        # Lente
        lente_marca = request.POST.get("lente_marca")
        lente_valor = safe_decimal(request.POST.get("lente_valor"))
        
        # Pagamento
        forma_pagamento = request.POST.get("forma_pagamento")

        # Valor total calculado no backend
        valor_total = armacao_valor + lente_valor

        # Observações
        observacoes = request.POST.get("observacoes")

        cliente = Cliente.objects.get(id=cliente_id)

        OrdemServico.objects.create(
            numero_os=numero_os,
            cliente=cliente,
            tipo_servico=tipo_servico,
            data_prevista=data_prevista,

            od_esferico=od_esferico,
            od_cilindrico=od_cilindrico,
            od_eixo=od_eixo,
            od_adicao=od_adicao,
            oe_esferico=oe_esferico,
            oe_cilindrico=oe_cilindrico,
            oe_eixo=oe_eixo,
            oe_adicao=oe_adicao,

            armacao_marca=armacao_marca,
            armacao_modelo=armacao_modelo,
            armacao_valor=armacao_valor,

            lente_marca=lente_marca,
            lente_valor=lente_valor,

            forma_pagamento=forma_pagamento,
            valor_total=valor_total,

            observacoes=observacoes
        )

        return redirect("todas_os")
    
    os_em_andamento = OrdemServico.objects.filter(status__iexact="Em Produção").count()
    os_prontas = OrdemServico.objects.filter(status__iexact="Pronta").count()

    return render(request, "cadastrar_os.html", {
        "clientes": clientes,
        "os_em_andamento": os_em_andamento,
        "os_prontas": os_prontas, 
        "numero_os": numero_os_automatico
    })

def editar_os(request, os_id):
    os = get_object_or_404(OrdemServico, id=os_id)
    clientes = Cliente.objects.all()

    if request.method == "POST":
        os.numero_os = request.POST.get("numero_os")
        os.cliente_id = request.POST.get("cliente")
        os.tipo_servico = request.POST.get("tipo_servico")
        os.data_prevista = request.POST.get("data_prevista")

        # Prescrição
        os.od_esferico = request.POST.get("od_esferico")
        os.od_cilindrico = request.POST.get("od_cilindrico")
        os.od_eixo = request.POST.get("od_eixo")
        os.od_adicao = request.POST.get("od_adicao")
        os.oe_esferico = request.POST.get("oe_esferico")
        os.oe_cilindrico = request.POST.get("oe_cilindrico")
        os.oe_eixo = request.POST.get("oe_eixo")
        os.oe_adicao = request.POST.get("oe_adicao")

        # Armação
        os.armacao_marca = request.POST.get("armacao_marca")
        os.armacao_modelo = request.POST.get("armacao_modelo")
        os.armacao_valor = safe_decimal(request.POST.get("armacao_valor"))

        # Lente
        os.lente_marca = request.POST.get("lente_marca")
        os.lente_valor = safe_decimal(request.POST.get("lente_valor"))

        # Pagamento
        os.forma_pagamento = request.POST.get("forma_pagamento")

        # Valor total calculado no backend
        os.valor_total = os.armacao_valor + os.lente_valor

        # Observações
        os.observacoes = request.POST.get("observacoes")

        os.save()
        return redirect("todas_os")

    return render(request, "cadastrar_os.html", {
        "clientes": clientes,
        "os": os  # <-- passamos a OS para o template preencher os campos
    })

def excluir_os(request, os_id):
    os = get_object_or_404(OrdemServico, id=os_id)
    os.delete()
    return redirect('todas_os')


def todas_os(request):
    ordens = OrdemServico.objects.all().order_by('-id')

    os_em_andamento = OrdemServico.objects.filter(status__iexact="Em Produção").count()
    os_prontas = OrdemServico.objects.filter(status__iexact="Pronta").count()

    return render(request, "todas_os.html", {"ordens": ordens, "os_em_andamento": os_em_andamento, "os_prontas": os_prontas})

def todos_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, "todos_clientes.html", {"clientes": clientes})

def buscar_clientes(request):
    termo = request.GET.get('q', '').strip()
    if termo == '':
        # se quiser retornar todos quando vazio, comente a linha abaixo e descomente a próxima
        # return JsonResponse({'clientes': []})
        clientes = Cliente.objects.all().order_by('nome')  # <-- alternativa: retornar todos
    else:
        clientes = Cliente.objects.filter(
            Q(nome__icontains=termo) |
            Q(sobrenome__icontains=termo) |
            Q(cpf__icontains=termo)
        ).order_by('nome')[:100]  # limite para 100 resultados

    data = []
    for c in clientes:
        data.append({
            'id': c.id,
            'nome': f"{c.nome} {c.sobrenome}".strip(),
            'cpf': c.cpf,
            'telefone': c.telefone or '',
            'email': c.email or '',
            'cidade': c.cidade or '',
            'estado': c.estado or '',
        })
    return JsonResponse({'clientes': data})

def buscar_os(request):
    query = request.GET.get('q', '').strip()
    status = request.GET.get('status', '').strip()

    ordens = OrdemServico.objects.all()

    # 🔍 filtro por busca
    if query:
        ordens = ordens.filter(
            Q(id__icontains=query) | Q(cliente__nome__icontains=query)
        )

    # 🔍 filtro por status
    if status:
        ordens = ordens.filter(status=status)

    data = []
    for os in ordens:
        data.append({
            "id": os.id,
            "status": os.status,
            "status_display": os.get_status_display() if hasattr(os, "get_status_display") else os.status,
            "cliente": os.cliente.nome,
            "tipo_servico": os.tipo_servico,
            "valor": float(os.valor_total) if hasattr(os, "valor_total") else 0,
            "forma_pagamento": os.forma_pagamento or "",
            "data_entrega": os.data_prevista.strftime("%d/%m/%Y") if os.data_prevista else "",
            "observacoes": os.observacoes or "",
            "link_editar": f"/os/editar/{os.id}/",
            "link_excluir": f"/os/excluir/{os.id}/",
            "link_status_producao": f"/os/alterar_status/{os.id}/Em Produção/",
            "link_status_pronta": f"/os/alterar_status/{os.id}/Pronta/",
            "link_status_entregue": f"/os/alterar_status/{os.id}/Entregue/",
        })

    return JsonResponse({"ordens": data})

def alterar_status(request, os_id, novo_status):
    os = get_object_or_404(OrdemServico, id=os_id)

    # só aceita valores válidos
    if novo_status in dict(OrdemServico.STATUS_CHOICES):
        os.status = novo_status
        os.save()

    return redirect("todas_os")


