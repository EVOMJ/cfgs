import flet as ft
import json
import os
from datetime import datetime

# ---------- CONFIGURAÇÕES GLOBAIS ----------
CONFIG_FILE = "app_config.json"
USAGE_FILE = "user_data_usage.json"
DEFAULT_CONFIG = {
    "theme": "light",
    "notifications": True,
    "sounds": False,
    "privacy_mode": False,
    "data_collection": True
}

# ---------- CONFIGURAÇÃO DE DADOS DO USUÁRIO ----------
def carregar_dados_uso():
    """Carrega dados de uso do usuário"""
    dados_padrao = {
        "armazenamento_usado": "125 MB",
        "cache_size": "45 MB",
        "ultimo_backup": "Não realizado",
        "tempo_uso": "15 horas",
        "config_salvas": 12,
        "preferencias": ["tema_escuro", "notificacoes"],
        "atividades_recentes": []
    }
    
    try:
        if os.path.exists(USAGE_FILE):
            with open(USAGE_FILE, 'r', encoding='utf-8') as f:
                return {**dados_padrao, **json.load(f)}
    except Exception:
        pass
    return dados_padrao

def salvar_dados_uso(dados):
    """Salva dados de uso do usuário"""
    try:
        with open(USAGE_FILE, 'w', encoding='utf-8') as f:
            json.dump(dados, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Erro ao salvar dados de uso: {e}")
        return False

# ---------- FUNÇÕES UTILITÁRIAS ----------
def carregar_config():
    """Carrega configurações do arquivo"""
    try:
        if os.path.exists(CONFIG_FILE):
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                return {**DEFAULT_CONFIG, **json.load(f)}
    except Exception:
        pass
    return DEFAULT_CONFIG.copy()

def salvar_config(config):
    """Salva configurações no arquivo"""
    try:
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"Erro ao salvar configurações: {e}")

def get_tema(theme_name):
    """Retorna cores do tema"""
    temas = {
        "light": {
            "primary": "#1a73e8",
            "secondary": "#4285f4",
            "surface": "#ffffff",
            "background": "#f8f9fa",
            "on_surface": "#202124",
            "on_primary": "#ffffff",
            "card": "#ffffff",
            "divider": "#dadce0",
            "success": "#0f9d58",
            "warning": "#f4b400",
            "error": "#db4437",
            "info": "#1a73e8"
        },
        "dark": {
            "primary": "#8ab4f8",
            "secondary": "#669df6",
            "surface": "#202124",
            "background": "#202124",
            "on_surface": "#e8eaed",
            "on_primary": "#202124",
            "card": "#2d2e30",
            "divider": "#3c4043",
            "success": "#81c995",
            "warning": "#fde293",
            "error": "#f28b82",
            "info": "#8ab4f8"
        }
    }
    return temas.get(theme_name, temas["light"])

# ---------- COMPONENTES REUTILIZÁVEIS ----------
def criar_botao_primario(texto, icone, on_click, largura=None, expandir=False):
    """Cria um botão primário estilizado"""
    return ft.FilledButton(
        content=ft.Row([
            ft.Icon(icone, size=20),
            ft.Text(texto, weight="bold"),
        ], alignment="center", tight=True),
        on_click=on_click,
        style=ft.ButtonStyle(
            color=ft.Colors.WHITE,
            bgcolor={"": "#1a73e8", "hovered": "#1669c7"},
            padding=18,
            shape=ft.RoundedRectangleBorder(radius=12)
        ),
        width=largura,
        expand=expandir
    )

def criar_botao_secundario(texto, icone, on_click, largura=None, expandir=False):
    """Cria um botão secundário estilizado"""
    return ft.OutlinedButton(
        content=ft.Row([
            ft.Icon(icone, size=18),
            ft.Text(texto),
        ], alignment="center", tight=True),
        on_click=on_click,
        style=ft.ButtonStyle(
            padding=16,
            shape=ft.RoundedRectangleBorder(radius=10)
        ),
        width=largura,
        expand=expandir
    )

def criar_card_estatistica(titulo, valor, icone, theme, subtitulo=None):
    """Cria um card de estatística do usuário"""
    return ft.Card(
        elevation=2,
        content=ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Icon(icone, size=24, color=theme["primary"]),
                    ft.Text(titulo, size=14, color=theme["on_surface"], weight="medium"),
                ]),
                ft.Text(valor, size=20, weight="bold", color=theme["on_surface"]),
                ft.Text(subtitulo, size=12, color=theme["on_surface"]) if subtitulo else ft.Container()
            ], spacing=8),
            padding=16,
            width=180
        )
    )

# ---------- PÁGINA DE CONFIGURAÇÕES ----------
def configuracoes_view(page):
    config = carregar_config()
    dados_uso = carregar_dados_uso()
    theme = get_tema(config["theme"])
    
    def mostrar_toast(mensagem, tipo="info"):
        """Mostra um toast estilizado"""
        cores = {
            "success": theme["success"],
            "warning": theme["warning"],
            "error": theme["error"],
            "info": theme["info"]
        }
        
        page.show_snack_bar(
            ft.SnackBar(
                content=ft.Text(mensagem, color="white"),
                bgcolor=cores.get(tipo, theme["primary"]),
                duration=2000,
                behavior=ft.SnackBarBehavior.FLOATING,
                shape=ft.RoundedRectangleBorder(radius=8)
            )
        )
    
    # Funções de controle
    def alternar_tema(e):
        novo_tema = "dark" if config["theme"] == "light" else "light"
        config["theme"] = novo_tema
        salvar_config(config)
        page.theme_mode = ft.ThemeMode.DARK if novo_tema == "dark" else ft.ThemeMode.LIGHT
        page.update()
        page.views.clear()
        page.views.append(configuracoes_view(page))
        page.update()
    
    def toggle_notificacoes(e):
        config["notifications"] = e.control.value
        salvar_config(config)
        mostrar_toast(f"Notificações {'ativadas' if e.control.value else 'desativadas'}", "info")
    
    def toggle_sons(e):
        config["sounds"] = e.control.value
        salvar_config(config)
        mostrar_toast(f"Sons {'ativados' if e.control.value else 'desativados'}", "info")
    
    def toggle_privacidade(e):
        config["privacy_mode"] = e.control.value
        salvar_config(config)
        mostrar_toast(f"Modo privacidade {'ativado' if e.control.value else 'desativado'}", "info")
    
    def toggle_coleta_dados(e):
        config["data_collection"] = e.control.value
        salvar_config(config)
        mostrar_toast(f"Coleta de dados {'ativada' if e.control.value else 'desativada'}", "info")
    
    def resetar_configuracoes(e):
        config.update(DEFAULT_CONFIG)
        salvar_config(config)
        
        # Atualizar controles
        switch_notificacoes.value = config["notifications"]
        switch_sons.value = config["sounds"]
        switch_privacidade.value = config["privacy_mode"]
        switch_coleta_dados.value = config["data_collection"]
        
        # Atualizar tema
        if page.theme_mode != (ft.ThemeMode.LIGHT if config["theme"] == "light" else ft.ThemeMode.DARK):
            page.theme_mode = ft.ThemeMode.LIGHT if config["theme"] == "light" else ft.ThemeMode.DARK
            page.views.clear()
            page.views.append(configuracoes_view(page))
        
        mostrar_toast("Configurações restauradas com sucesso!", "success")
        page.update()
    
    def visualizar_dados_uso(e):
        """Abre os dados de uso do usuário"""
        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Row([
                ft.Icon(ft.Icons.DATA_USAGE, color=theme["primary"]),
                ft.Text("Seus Dados de Uso", weight="bold"),
            ]),
            content=ft.Container(
                content=ft.Column([
                    # Estatísticas principais - AGORA EM LINHA RETA
                    ft.Row([
                        criar_card_estatistica(
                            "Armazenamento", 
                            dados_uso["armazenamento_usado"], 
                            ft.Icons.STORAGE, 
                            theme,
                            "Espaço utilizado"
                        ),
                        criar_card_estatistica(
                            "Cache", 
                            dados_uso["cache_size"], 
                            ft.Icons.CACHED, 
                            theme,
                            "Dados temporários"
                        ),
                        criar_card_estatistica(
                            "Tempo de Uso", 
                            dados_uso["tempo_uso"], 
                            ft.Icons.ACCESS_TIME, 
                            theme,
                            "Total no app"
                        ),
                    ], spacing=10, scroll=ft.ScrollMode.ADAPTIVE),
                    
                    ft.Row([
                        criar_card_estatistica(
                            "Configurações", 
                            f"{dados_uso['config_salvas']} salvas", 
                            ft.Icons.SETTINGS, 
                            theme,
                            "Preferências"
                        ),
                    ], spacing=10),
                    
                    ft.Divider(),
                    
                    # Preferências do usuário - AGORA EM LINHA RETA
                    ft.Text("Suas Preferências:", weight="bold", size=16),
                    ft.Container(
                        content=ft.Row([  # MUDADO: Row em vez de Wrap
                            ft.Chip(
                                label=ft.Text(pref.replace('_', ' ').title()),
                                bgcolor=theme["primary"] + "20",
                                on_click=None
                            ) for pref in dados_uso["preferencias"]
                        ], scroll=ft.ScrollMode.ADAPTIVE, spacing=8),
                        padding=10
                    ),
                    
                    # Último backup - AGORA EM LINHA RETA
                    ft.Card(
                        content=ft.Container(
                            content=ft.Row([  # MUDADO: Row em vez de ListTile
                                ft.Icon(ft.Icons.BACKUP, color=theme["primary"], size=24),
                                ft.Column([
                                    ft.Text("Backup de Dados", weight="bold", size=16),
                                    ft.Text(f"Último backup: {dados_uso['ultimo_backup']}", size=14),
                                ], expand=True),
                                ft.FilledButton(
                                    "Fazer Backup",
                                    icon=ft.Icons.BACKUP,
                                    on_click=fazer_backup
                                )
                            ], alignment="center"),
                            padding=15
                        )
                    )
                    
                ], scroll=ft.ScrollMode.ADAPTIVE),
                width=500,
                height=400,
            ),
            actions=[
                ft.Row([
                    criar_botao_secundario("Exportar Dados", ft.Icons.FILE_DOWNLOAD, 
                                        lambda e: exportar_dados(), expandir=True),
                    criar_botao_primario("Fechar", ft.Icons.CLOSE, 
                                       lambda e: page.close(dialog), expandir=True),
                ], alignment="end", spacing=10)
            ],
            actions_alignment="end"
        )
        page.open(dialog)
    
    def fazer_backup(e):
        """Simula backup dos dados"""
        dados_uso["ultimo_backup"] = datetime.now().strftime("%d/%m/%Y %H:%M")
        salvar_dados_uso(dados_uso)
        mostrar_toast("Backup realizado com sucesso!", "success")
        page.close(page.dialog)
        visualizar_dados_uso(e)
    
    def exportar_dados():
        """Exporta dados do usuário"""
        try:
            # Simular exportação
            dados_str = json.dumps(dados_uso, indent=2, ensure_ascii=False)
            mostrar_toast("Dados exportados com sucesso!", "success")
        except Exception as ex:
            mostrar_toast(f"Erro ao exportar dados: {str(ex)}", "error")
    
    def limpar_cache(e):
        """Limpa cache do usuário - AGORA EM LINHA RETA"""
        dados_uso["cache_size"] = "0 MB"
        dados_uso["armazenamento_usado"] = "80 MB"
        salvar_dados_uso(dados_uso)
        mostrar_toast("Cache limpo com sucesso! 45MB liberados.", "success")
        
        # Atualizar a interface
        page.views.clear()
        page.views.append(configuracoes_view(page))
        page.update()
    
    def abrir_suporte(e):
        """Abre interface de suporte"""
        mostrar_toast("Conectando com suporte...", "info")
    
    def buscar_configuracoes(e):
        """Busca nas configurações"""
        mostrar_toast("Digite para buscar configurações...", "info")
    
    # Componentes da UI
    app_bar = ft.AppBar(
        title=ft.Text("Configurações", weight="bold", color=theme["on_primary"]),
        bgcolor=theme["primary"],
        center_title=True,
        elevation=3,
        actions=[
            ft.IconButton(
                ft.Icons.SEARCH,
                icon_color=theme["on_primary"],
                tooltip="Buscar configurações",
                on_click=buscar_configuracoes
            ),
        ]
    )
    
    # Switches
    switch_notificacoes = ft.Switch(value=config["notifications"], on_change=toggle_notificacoes)
    switch_sons = ft.Switch(value=config["sounds"], on_change=toggle_sons)
    switch_privacidade = ft.Switch(value=config["privacy_mode"], on_change=toggle_privacidade)
    switch_coleta_dados = ft.Switch(value=config.get("data_collection", True), on_change=toggle_coleta_dados)
    
    # Seção Geral
    secao_geral = ft.Column([
        ft.Text("Geral", size=18, weight="bold", color=theme["on_surface"]),
        ft.Card(
            content=ft.Container(
                content=ft.Column([
                    ft.ListTile(
                        leading=ft.Icon(ft.Icons.NOTIFICATIONS_ACTIVE, color=theme["primary"]),
                        title=ft.Text("Notificações", color=theme["on_surface"]),
                        subtitle=ft.Text("Receber notificações push", color=theme["on_surface"]),
                        trailing=switch_notificacoes
                    ),
                    ft.Divider(color=theme["divider"]),
                    ft.ListTile(
                        leading=ft.Icon(ft.Icons.VOLUME_UP, color=theme["primary"]),
                        title=ft.Text("Sons do aplicativo", color=theme["on_surface"]),
                        subtitle=ft.Text("Efeitos sonoros e feedback", color=theme["on_surface"]),
                        trailing=switch_sons
                    ),
                    ft.Divider(color=theme["divider"]),
                    ft.ListTile(
                        leading=ft.Icon(ft.Icons.BRIGHTNESS_4, color=theme["primary"]),
                        title=ft.Text("Tema do app", color=theme["on_surface"]),
                        subtitle=ft.Text("Aparência visual da aplicação", color=theme["on_surface"]),
                        trailing=ft.IconButton(
                            ft.Icons.BRIGHTNESS_4,
                            icon_color=theme["primary"],
                            on_click=alternar_tema,
                            tooltip="Alternar tema"
                        )
                    )
                ]),
                padding=10
            )
        )
    ], spacing=10)
    
    # Seção Privacidade
    secao_privacidade = ft.Column([
        ft.Text("Privacidade & Segurança", size=18, weight="bold", color=theme["on_surface"]),
        ft.Card(
            content=ft.Container(
                content=ft.Column([
                    ft.ListTile(
                        leading=ft.Icon(ft.Icons.PRIVACY_TIP, color=theme["primary"]),
                        title=ft.Text("Modo privacidade", color=theme["on_surface"]),
                        subtitle=ft.Text("Limitar coleta de dados", color=theme["on_surface"]),
                        trailing=switch_privacidade
                    ),
                    ft.Divider(color=theme["divider"]),
                    ft.ListTile(
                        leading=ft.Icon(ft.Icons.DATA_USAGE, color=theme["primary"]),
                        title=ft.Text("Coleta de dados", color=theme["on_surface"]),
                        subtitle=ft.Text("Compartilhar dados para melhorias", color=theme["on_surface"]),
                        trailing=switch_coleta_dados
                    ),
                    ft.Divider(color=theme["divider"]),
                    ft.ListTile(
                        leading=ft.Icon(ft.Icons.SECURITY, color=theme["primary"]),
                        title=ft.Text("Política de Privacidade", color=theme["on_surface"]),
                        trailing=ft.Icon(ft.Icons.CHEVRON_RIGHT, color=theme["on_surface"]),
                        on_click=lambda e: mostrar_toast("Abrindo política de privacidade...", "info")
                    )
                ]),
                padding=10
            )
        )
    ], spacing=10)
    
    # Seção Dados do Usuário - AGORA EM LINHA RETA
    secao_dados_usuario = ft.Column([
        ft.Text("Seus Dados", size=18, weight="bold", color=theme["on_surface"]),
        ft.Card(
            content=ft.Container(
                content=ft.Column([
                    # Limpar Cache - AGORA EM LINHA RETA
                    ft.Row([
                        ft.Icon(ft.Icons.STORAGE, color=theme["primary"], size=28),
                        ft.Column([
                            ft.Text("Limpar Cache", weight="bold", size=16, color=theme["on_surface"]),
                            ft.Text(f"Liberar {dados_uso['cache_size']} de espaço", size=14, color=theme["on_surface"]),
                        ], expand=True),
                        ft.FilledButton(
                            "Limpar Agora",
                            icon=ft.Icons.DELETE_SWEEP,
                            on_click=limpar_cache,
                            style=ft.ButtonStyle(
                                bgcolor=theme["primary"],
                                color=ft.Colors.WHITE
                            )
                        )
                    ], alignment="center"),
                    
                    ft.Divider(color=theme["divider"]),
                    
                    # Meus dados de uso - AGORA EM LINHA RETA
                    ft.Row([
                        ft.Icon(ft.Icons.DATA_USAGE, color=theme["primary"], size=28),
                        ft.Column([
                            ft.Text("Meus dados de uso", weight="bold", size=16, color=theme["on_surface"]),
                            ft.Text("Visualizar estatísticas e preferências", size=14, color=theme["on_surface"]),
                        ], expand=True),
                        ft.Row([
                            ft.IconButton(
                                ft.Icons.FILE_DOWNLOAD,
                                icon_color=theme["primary"],
                                tooltip="Exportar dados",
                                on_click=exportar_dados
                            ),
                            ft.IconButton(
                                ft.Icons.ANALYTICS,
                                icon_color=theme["primary"],
                                tooltip="Ver dados de uso",
                                on_click=visualizar_dados_uso
                            )
                        ], spacing=5)
                    ], alignment="center"),
                    
                    ft.Divider(color=theme["divider"]),
                    
                    # Backup de dados - AGORA EM LINHA RETA
                    ft.Row([
                        ft.Icon(ft.Icons.BACKUP, color=theme["primary"], size=28),
                        ft.Column([
                            ft.Text("Backup de dados", weight="bold", size=16, color=theme["on_surface"]),
                            ft.Text(f"Último: {dados_uso['ultimo_backup']}", size=14, color=theme["on_surface"]),
                        ], expand=True),
                        ft.FilledButton(
                            "Fazer Backup",
                            icon=ft.Icons.BACKUP,
                            on_click=fazer_backup,
                            style=ft.ButtonStyle(
                                bgcolor=theme["success"],
                                color=ft.Colors.WHITE
                            )
                        )
                    ], alignment="center")
                ]),
                padding=15
            )
        )
    ], spacing=10)
    
    # Botões de ação
    botoes_acao = ft.Column([
        ft.Row([
            criar_botao_primario("Restaurar Padrões", ft.Icons.RESTORE, resetar_configuracoes, expandir=True),
            criar_botao_secundario("Suporte", ft.Icons.SUPPORT_AGENT, abrir_suporte, expandir=True),
        ], spacing=15),
        ft.Container(
            content=ft.Text(
                "Suas configurações são salvas automaticamente",
                size=12,
                color=theme["on_surface"],
                text_align=ft.TextAlign.CENTER
            ),
            padding=ft.padding.only(top=10)
        )
    ], spacing=15, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
    
    # Conteúdo principal
    conteudo_principal = ft.Container(
        content=ft.Column([
            secao_geral,
            secao_privacidade,
            secao_dados_usuario,
            ft.Divider(height=20),
            botoes_acao
        ], spacing=25, scroll=ft.ScrollMode.ADAPTIVE),
        padding=20,
        expand=True
    )
    
    return ft.View(
        route="/config",
        controls=[app_bar, conteudo_principal],
        bgcolor=theme["background"]
    )

# ---------- APP PRINCIPAL ----------
def main(page: ft.Page):
    # Configurações da janela
    page.window.width = 500
    page.window.height = 800
    page.window.min_width = 500
    page.window.min_height = 800
    page.window.max_width = 500
    page.window.max_height = 800
    page.window.title = "Sistema Acadêmico - Configurações"
    page.padding = 0
    
    # Configuração inicial do tema
    config = carregar_config()
    page.theme_mode = ft.ThemeMode.LIGHT if config["theme"] == "light" else ft.ThemeMode.DARK
    
    def mudar_rota(route):
        page.views.clear()
        page.views.append(configuracoes_view(page))
        page.update()
    
    page.on_route_change = mudar_rota
    page.go("/config")

# Executar o app
if __name__ == "__main__":
    ft.app(target=main)
