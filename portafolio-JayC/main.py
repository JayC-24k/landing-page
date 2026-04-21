import flet as ft


class PortafolioWeb(ft.Container):
    def __init__(self, page: ft.Page):
        super().__init__()
        self._page = page
        self._page.padding = 0
        self._page.fonts = {"Starjhol": "Starjhol.ttf"}
        self._page.title = "Mi Portafolio"
        
        # Iniciar con tema claro
        self._page.theme_mode = ft.ThemeMode.LIGHT
        self.is_dark_mode = False
        
        # Variables para mantener el estado
        self.current_page_index = 0  # 0: inicio, 1: servicios, 2: resumen, 3: contacto
        self.current_resumen_index = 0  # 0: experiencia, 1: educación, 2: habilidades

        self.color_primaria = ft.Colors.GREEN_500
        self.color_secundaria = ft.Colors.BLUE_GREY_800
        
        # Botones de resumen (los crearemos después)
        self.btn_experiencia = None
        self.btn_educacion = None
        self.btn_habilidades = None
        
        # Colores que cambiarán con el modo
        self.update_colors()

        self.build_ui()

    def update_colors(self):
        """Actualiza los colores según el modo actual"""
        if self.is_dark_mode:
            self.bg_surface = ft.Colors.GREY_900
            self.bg_card = ft.Colors.GREY_800
            self.bg_card_light = ft.Colors.GREY_800
            self.text_primary = ft.Colors.WHITE
            self.text_secondary = ft.Colors.GREY_300
            self.text_tertiary = ft.Colors.GREY_400
            self.stat_bg = ft.Colors.GREEN_900
            self.service_bg = ft.Colors.GREY_800
            self.card_info_bg = ft.Colors.GREEN_900
        else:
            self.bg_surface = ft.Colors.WHITE
            self.bg_card = ft.Colors.WHITE
            self.bg_card_light = ft.Colors.BLUE_GREY_50
            self.text_primary = ft.Colors.BLACK87
            self.text_secondary = ft.Colors.BLACK54
            self.text_tertiary = ft.Colors.BLACK45
            self.stat_bg = ft.Colors.GREEN_50
            self.service_bg = ft.Colors.BLUE_GREY_50
            self.card_info_bg = ft.Colors.GREEN_50

    def build_ui(self):
        self.cambiar_modo = ft.IconButton(
            icon=ft.Icons.DARK_MODE if not self.is_dark_mode else ft.Icons.LIGHT_MODE,
            bgcolor=self.color_primaria,
            icon_color=ft.Colors.WHITE,
            tooltip="Cambiar modo",
            on_click=self.cambiar_modo_oscuro,
        )

        self.Animation_style = ft.Animation(800, ft.AnimationCurve.EASE_OUT_CUBIC)

        # Inicializar los frames con los colores actuales
        self.crear_frames()
        
        # Aplicar el estado guardado de las páginas
        self.aplicar_estado_paginas()

        content = ft.Column(
            expand=True,
            spacing=0,
            controls=[
                # ── Navbar ──────────────────────────────────────────────
                ft.Container(
                    padding=18,
                    bgcolor=self.color_secundaria,
                    content=ft.ResponsiveRow(
                        spacing=12,
                        run_spacing=12,
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Container(
                                col={"xs": 12, "md": 3},
                                content=ft.Text(
                                    "Sobre mi",
                                    size=28,
                                    weight=ft.FontWeight.W_900,
                                    color=ft.Colors.GREEN_100,
                                ),
                            ),
                            ft.Container(
                                col={"xs": 12, "md": 8},
                                content=ft.ResponsiveRow(
                                    spacing=6,
                                    run_spacing=6,
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    controls=[
                                        ft.TextButton(
                                            content=ft.Text("Inicio", color=ft.Colors.WHITE),
                                            col={"xs": 12, "sm": 6, "md": 3},
                                            on_click=lambda e: self.cambiar_pagina(0),
                                        ),
                                        ft.TextButton(
                                            content=ft.Text("Servicios", color=ft.Colors.WHITE),
                                            col={"xs": 12, "sm": 6, "md": 3},
                                            on_click=lambda e: self.cambiar_pagina(1),
                                        ),
                                        ft.TextButton(
                                            content=ft.Text("Resumen", color=ft.Colors.WHITE),
                                            col={"xs": 12, "sm": 6, "md": 3},
                                            on_click=lambda e: self.cambiar_pagina(2),
                                        ),
                                        ft.TextButton(
                                            content=ft.Text("Contacto", color=ft.Colors.WHITE),
                                            col={"xs": 12, "sm": 6, "md": 3},
                                            on_click=lambda e: self.cambiar_pagina(3),
                                        ),
                                    ],
                                ),
                            ),
                            ft.Container(
                                col={"xs": 12, "md": 1},
                                alignment=ft.Alignment(1, 0),
                                content=self.cambiar_modo,
                            ),
                        ],
                    ),
                ),
                # ── Páginas ──────────────────────────────────────────────
                ft.Container(
                    expand=True,
                    content=ft.Stack(
                        controls=[
                            self.frame_inicio,
                            self.frame_servicio,
                            self.frame_resumen,
                            self.frame_contacto,
                        ]
                    ),
                ),
                # ── Footer ───────────────────────────────────────────────
                ft.Container(
                    padding=20,
                    bgcolor=self.color_secundaria,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Text(
                        "© 2026 Portafolio personal",
                        color="white"
                    )
                ),      
            ],
        )

        self._page.add(content)

    def aplicar_estado_paginas(self):
        """Aplica el estado guardado de las páginas después de reconstruir la UI"""
        # Restaurar la página principal activa
        frames = [
            self.frame_inicio,
            self.frame_servicio,
            self.frame_resumen,
            self.frame_contacto,
        ]
        for i, frame in enumerate(frames):
            frame.offset = ft.Offset(0 if i == self.current_page_index else -2, 0)
        
        # Restaurar la pestaña activa en resumen
        self.actualizar_botones_resumen()

    def crear_frames(self):
        """Crea todos los frames con los colores actuales"""
        self.frame_inicio = ft.Container(
            expand=True,
            padding=20,
            bgcolor=self.bg_surface,
            border_radius=ft.border_radius.only(top_left=20, top_right=20),
            animate_offset=self.Animation_style,
            offset=ft.Offset(0, 0),
            content=self.build_inicio(),
        )

        self.frame_servicio = ft.Container(
            expand=True,
            padding=20,
            bgcolor=self.bg_surface,
            border_radius=ft.border_radius.only(top_left=20, top_right=20),
            animate_offset=self.Animation_style,
            offset=ft.Offset(-2, 0),
            content=self.build_servicio(),
        )

        self.frame_resumen = ft.Container(
            expand=True,
            padding=20,
            bgcolor=self.bg_surface,
            border_radius=ft.border_radius.only(top_left=20, top_right=20),
            animate_offset=self.Animation_style,
            offset=ft.Offset(-2, 0),
            content=self.build_resumen(),
        )

        self.frame_contacto = ft.Container(
            expand=True,
            padding=20,
            bgcolor=self.bg_surface,
            border_radius=ft.border_radius.only(top_left=20, top_right=20),
            animate_offset=self.Animation_style,
            offset=ft.Offset(-2, 0),
            content=self.build_contacto(),
        )

    # ── Secciones ─────────────────────────────────────────────────────────────

    def build_inicio(self):
        return ft.ResponsiveRow(
            expand=True,
            spacing=20,
            run_spacing=20,
            controls=[
                ft.Container(
                    col={"xs": 12, "md": 7},
                    padding=20,
                    content=ft.Column(
                        spacing=20,
                        horizontal_alignment=ft.CrossAxisAlignment.START,
                        controls=[
                            ft.Text(
                                "Hola, soy Juan Camilo Trujillo Ramirez",
                                size=44,
                                weight=ft.FontWeight.W_900,
                                color=self.color_secundaria,
                            ),
                            ft.Text(
                                "Diseño y desarrollo experiencias digitales con estilo claro, funcional y práctico.",
                                size=20,
                                color=self.text_secondary,
                            ),
                            ft.Text(
                                "Transformo ideas en soluciones reales, desde portafolios con personalidad hasta aplicaciones profesionales.",
                                size=16,
                                color=self.text_tertiary,
                            ),
                            ft.Row(
                                spacing=12,
                                controls=[
                                    ft.ElevatedButton(
                                        "Ver mis servicios",
                                        bgcolor=self.color_primaria,
                                        color=ft.Colors.WHITE,
                                        on_click=lambda e: self.cambiar_pagina(1),
                                    ),
                                    ft.OutlinedButton(
                                        "Descargar perfil",
                                        on_click=lambda e: None,
                                    ),
                                ],
                            ),
                            ft.ResponsiveRow(
                                spacing=16,
                                run_spacing=16,
                                controls=[
                                    ft.Container(
                                        col={"xs": 12, "sm": 4},
                                        content=self.stat_card("Proyectos", "3"),
                                    ),
                                    ft.Container(
                                        col={"xs": 12, "sm": 4},
                                        content=self.stat_card("Experiencia", "3 años"),
                                    ),
                                    ft.Container(
                                        col={"xs": 12, "sm": 4},
                                        content=self.stat_card("Clientes", "2"),
                                    ),
                                ],
                            ),
                        ],
                    ),
                ),
                ft.Container(
                    col={"xs": 12, "md": 5},
                    height=360,
                    border_radius=20,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                    content=ft.Image(
                        src="foto.jpg",
                        fit=ft.BoxFit.COVER,
                    ),
                ),
            ],
        )

    def build_servicio(self):
        return ft.Column(
            expand=True,
            spacing=24,
            controls=[
                ft.Text(
                    "Servicios que ofrezco",
                    size=34,
                    weight=ft.FontWeight.W_900,
                    color=self.color_secundaria,
                ),
                ft.Text(
                    "Trabajo con imágenes, código y diseño para entregar productos visualmente atractivos y fáciles de usar.",
                    size=18,
                    color=self.text_secondary,
                ),
                ft.ResponsiveRow(
                    spacing=18,
                    run_spacing=18,
                    alignment=ft.MainAxisAlignment.START,
                    controls=[
                        ft.Container(
                            col={"xs": 12, "sm": 6, "md": 4},
                            expand=True,
                            content=self.service_card(
                                "Sitios web modernos",
                                "Desarrollo interfaces responsivas con HTML5, CSS y componentes atractivos.",
                                "html5.svg",
                            ),
                        ),
                        ft.Container(
                            col={"xs": 12, "sm": 6, "md": 4},
                            expand=True,
                            content=self.service_card(
                                "Apps con Python",
                                "Construyo herramientas efectivas para automatizar procesos y visualizar datos.",
                                "python.svg",
                            ),
                        ),
                        ft.Container(
                            col={"xs": 12, "sm": 6, "md": 4},
                            expand=True,
                            content=self.service_card(
                                "Diseño técnico",
                                "Integración de proyectos con CAD, modelado 3D y soluciones creativas.",
                                "solidworks.svg",
                            ),
                        ),
                        ft.Container(
                            col={"xs": 12, "sm": 6, "md": 4},
                            expand=True,
                            content=self.service_card(
                                "Interfaces interactivas",
                                "Experiencias dinámicas con React y JavaScript.",
                                "react.svg",
                            ),
                        ),
                        ft.Container(
                            col={"xs": 12, "sm": 6, "md": 4},
                            expand=True,
                            content=self.service_card(
                                "Contenido multimedia",
                                "Uso imágenes, video y animaciones para contar historias con claridad.",
                                "js.svg",
                            ),
                        ),
                        ft.Container(
                            col={"xs": 12, "sm": 6, "md": 4},
                            expand=True,
                            content=self.service_card(
                                "Análisis inteligente",
                                "Optimizaciones basadas en datos que mejoran cada proyecto.",
                                "matlab.svg",
                            ),
                        ),
                    ],
                ),
            ],
        )

    def build_resumen(self):
        self.titulo_resumen = ft.Text(
            "Mi experiencia profesional",
            size=32,
            weight=ft.FontWeight.W_900,
            color=self.color_primaria,
        )
        
        self.frame_experiencia = ft.Container(
            expand=True,
            visible=True,
            content=ft.Column(
                spacing=16,
                controls=[
                    ft.Text(
                        "Ingeniero de software con enfoque en proyectos reales, diseño elegante y soluciones funcionales.",
                        size=18,
                        color=self.text_primary,
                    ),
                    self.card_info(
                        "Desarrollo web completo",
                        "Integro front-end y back-end con una experiencia intuitiva y moderna.",
                        "html5.svg",
                    ),
                    self.card_info(
                        "Herramientas inteligentes",
                        "Automatizo procesos y construyo aplicaciones interactivas con Python y JavaScript.",
                        "python.svg",
                    ),
                ],
            ),
        )

        self.frame_educacion = ft.Container(
            expand=True,
            visible=False,
            content=ft.Column(
                spacing=16,
                controls=[
                    ft.Text(
                        "Formación sólida y actualizada para desarrollar proyectos con sentido y estilo.",
                        size=18,
                        color=self.text_primary,
                    ),
                    self.card_info(
                        "Ingeniería de Software",
                        "Estudios universitarios que incluyen programación, bases de datos y arquitectura de software.",
                        "matlab.svg",
                    ),
                    self.card_info(
                        "Tecnico en desarrollo de Software",
                        "Estudios técnicos que incluyen programación, creacion de paginas web y arquitectura de software.",
                        "html5.svg",
                    ),
                    self.card_info(
                        "Aprendizaje constante",
                        "Capacitación en UI/UX, diseño responsivo y nuevas tecnologías.",
                        "react.svg",
                    ),
                ],
            ),
        )

        self.frame_habilidades = ft.Container(
            expand=True,
            visible=False,
            content=ft.Column(
                spacing=18,
                controls=[
                    ft.Text(
                        "Habilidades técnicas que impulsan cada proyecto con calidad y detalle.",
                        size=18,
                        color=self.text_primary,
                    ),
                    self.skill_row("Python", 0.95, "python.svg"),
                    self.skill_row("JavaScript", 0.88, "js.svg"),
                    self.skill_row("HTML/CSS", 0.92, "html5.svg"),
                ],
            ),
        )

        # Crear los botones de resumen
        self.btn_experiencia = ft.ElevatedButton(
            "Experiencia",
            on_click=lambda e: self.cambiar_pagina_resumen(0),
        )
        
        self.btn_educacion = ft.OutlinedButton(
            "Educación",
            on_click=lambda e: self.cambiar_pagina_resumen(1),
        )
        
        self.btn_habilidades = ft.OutlinedButton(
            "Habilidades",
            on_click=lambda e: self.cambiar_pagina_resumen(2),
        )

        return ft.Column(
            expand=True,
            spacing=20,
            controls=[
                ft.ResponsiveRow(
                    spacing=12,
                    run_spacing=12,
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Container(
                            col={"xs": 12, "md": 6},
                            content=self.titulo_resumen,
                        ),
                        ft.Container(
                            col={"xs": 12, "md": 6},
                            content=ft.Row(
                                alignment=ft.MainAxisAlignment.END,
                                spacing=12,
                                controls=[
                                    self.btn_experiencia,
                                    self.btn_educacion,
                                    self.btn_habilidades,
                                ],
                            ),
                        ),
                    ],
                ),
                self.frame_experiencia,
                self.frame_educacion,
                self.frame_habilidades,
            ],
        )

    def build_contacto(self):
        return ft.Column(
            expand=True,
            spacing=24,
            controls=[
                ft.ResponsiveRow(
                    spacing=20,
                    run_spacing=20,
                    controls=[
                        ft.Container(
                            col={"xs": 12, "md": 7},
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text(
                                        "Hablemos de tu próximo proyecto",
                                        size=34,
                                        weight=ft.FontWeight.W_900,
                                        color=self.color_secundaria,
                                    ),
                                    ft.Text(
                                        "Estoy listo para colaborar, crear una propuesta personalizada o lanzar una idea con fuerza.",
                                        size=18,
                                        color=self.text_secondary,
                                    ),
                                ],
                            ),
                        ),
                        ft.Container(
                            col={"xs": 12, "md": 5},
                            width=220,
                            height=220,
                            border_radius=20,
                            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                            content=ft.Image(
                                src="GitHub.png",
                                fit=ft.BoxFit.CONTAIN,
                            ),
                        ),
                    ],
                ),
                ft.ResponsiveRow(
                    spacing=18,
                    run_spacing=18,
                    controls=[
                        ft.Container(
                            col={"xs": 12, "sm": 6, "md": 4},
                            content=self.contact_card(
                                "Correo", "jaze1012@gmail.com", "gmail.png"
                            ),
                        ),
                        ft.Container(
                            col={"xs": 12, "sm": 6, "md": 4},
                            content=self.contact_card(
                                "Teléfono", "+57 313 716 4757", "phone.png"
                            ),
                        ),
                        ft.Container(
                            col={"xs": 12, "sm": 6, "md": 4},
                            content=self.contact_card(
                                "GitHub", "https://github.com/JayC-24k", "github.png"
                            ),
                        ),
                    ],
                ),
                ft.Text(
                    "Escribe un mensaje para recibir una asesoría, comenzar un proyecto o compartir tu idea.",
                    size=16,
                    color=self.text_secondary,
                ),
            ],
        )

    # ── Widgets reutilizables ──────────────────────────────────────────────────

    def stat_card(self, title: str, value: str):
        return ft.Container(
            padding=16,
            width=140,
            border_radius=16,
            bgcolor=self.stat_bg,
            content=ft.Column(
                spacing=6,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text(
                        value,
                        size=24,
                        weight=ft.FontWeight.W_900,
                        color=self.color_primaria,
                    ),
                    ft.Text(title, size=14, color=self.text_tertiary),
                ],
            ),
        )

    def service_card(self, title: str, subtitle: str, icon_src: str):
        # Crear una sombra que funcione en ambos modos
        shadow_color = ft.Colors.with_opacity(0.08 if self.is_dark_mode else 0.12, 
                                              ft.Colors.WHITE if self.is_dark_mode else ft.Colors.BLACK)
        
        return ft.Container(
            expand=True,
            padding=20,
            border_radius=20,
            bgcolor=self.service_bg,
            shadow=ft.BoxShadow(
                blur_radius=12,
                color=shadow_color,
                offset=ft.Offset(0, 8),
            ),
            content=ft.Column(
                spacing=16,
                controls=[
                    ft.Image(
                        src=icon_src,
                        width=64,
                        height=64,
                        fit=ft.BoxFit.CONTAIN,
                    ),
                    ft.Text(
                        title,
                        size=18,
                        weight=ft.FontWeight.W_800,
                        color=self.color_secundaria,
                    ),
                    ft.Text(subtitle, size=14, color=self.text_secondary),
                ],
            ),
        )

    def card_info(self, title: str, description: str, icon_src: str):
        return ft.Container(
            padding=18,
            border_radius=20,
            bgcolor=self.card_info_bg,
            content=ft.Row(
                spacing=16,
                controls=[
                    ft.Image(
                        src=icon_src,
                        width=50,
                        height=50,
                        fit=ft.BoxFit.CONTAIN,
                    ),
                    ft.Column(
                        spacing=6,
                        controls=[
                            ft.Text(
                                title,
                                size=18,
                                weight=ft.FontWeight.W_900,
                                color=self.color_secundaria,
                            ),
                            ft.Text(description, size=14, color=self.text_secondary),
                        ],
                    ),
                ],
            ),
        )

    def skill_row(self, name: str, value: float, icon_src: str):
        return ft.Row(
            spacing=16,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Image(
                    src=icon_src,
                    width=36,
                    height=36,
                    fit=ft.BoxFit.CONTAIN,
                ),
                ft.Column(
                    expand=True,
                    spacing=8,
                    controls=[
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Text(
                                    name,
                                    size=16,
                                    weight=ft.FontWeight.W_700,
                                    color=self.color_secundaria,
                                ),
                                ft.Text(
                                    f"{int(value * 100)}%",
                                    size=14,
                                    color=self.text_secondary,
                                ),
                            ],
                        ),
                        ft.ProgressBar(value=value, color=self.color_primaria),
                    ],
                ),
            ],
        )

    def contact_card(self, title: str, detail: str, icon_src: str):
        return ft.Container(
            expand=True,
            padding=18,
            border_radius=20,
            bgcolor=self.service_bg,
            content=ft.Row(
                spacing=16,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        width=48,
                        height=48,
                        border_radius=16,
                        bgcolor=self.bg_surface if self.is_dark_mode else ft.Colors.WHITE,
                        padding=8,
                        content=ft.Image(
                            src=icon_src,
                            fit=ft.BoxFit.CONTAIN,
                        ),
                    ),
                    ft.Column(
                        spacing=6,
                        controls=[
                            ft.Text(
                                title,
                                size=14,
                                weight=ft.FontWeight.W_800,
                                color=self.color_secundaria,
                            ),
                            ft.Text(detail, size=14, color=self.text_secondary),
                        ],
                    ),
                ],
            ),
        )

    # ── Lógica de navegación ──────────────────────────────────────────────────

    def cambiar_pagina(self, index: int):
        self.current_page_index = index
        frames = [
            self.frame_inicio,
            self.frame_servicio,
            self.frame_resumen,
            self.frame_contacto,
        ]
        for i, frame in enumerate(frames):
            frame.offset = ft.Offset(0 if i == index else -2, 0)
        self._page.update()

    def cambiar_modo_oscuro(self, e):
        self.is_dark_mode = not self.is_dark_mode
        self.cambiar_modo.icon = ft.Icons.LIGHT_MODE if self.is_dark_mode else ft.Icons.DARK_MODE
        
        # Actualizar colores
        self.update_colors()
        
        # Reconstruir toda la UI con los nuevos colores
        self._page.controls.clear()
        self.build_ui()
        self._page.update()

    def cambiar_pagina_resumen(self, index: int):
        self.current_resumen_index = index
        titulos = [
            "Mi experiencia profesional",
            "Mi educación",
            "Mis habilidades",
        ]
        frames = [self.frame_experiencia, self.frame_educacion, self.frame_habilidades]
        for i, frame in enumerate(frames):
            frame.visible = i == index
        self.titulo_resumen.value = titulos[index]
        
        # Actualizar estilos de los botones
        self.actualizar_botones_resumen()
        
        self._page.update()
    
    def actualizar_botones_resumen(self):
        """Actualiza el estilo visual de los botones de resumen según cuál esté activo"""
        if self.btn_experiencia and self.btn_educacion and self.btn_habilidades:
            # Lista de botones
            botones = [self.btn_experiencia, self.btn_educacion, self.btn_habilidades]
            
            # Actualizar cada botón según si está activo o no
            for i, boton in enumerate(botones):
                if i == self.current_resumen_index:
                    # Botón activo: ElevatedButton
                    boton.style = None  # Reset style
                    boton.bgcolor = self.color_primaria
                    boton.color = ft.Colors.WHITE
                else:
                    # Botón inactivo: OutlinedButton
                    boton.style = ft.ButtonStyle(
                        side=ft.BorderSide(1, self.color_primaria),
                    )
                    boton.bgcolor = None
                    boton.color = self.color_primaria
            
            # Recrear los botones para aplicar los cambios correctamente
            self.btn_experiencia = self.crear_boton_resumen("Experiencia", 0)
            self.btn_educacion = self.crear_boton_resumen("Educación", 1)
            self.btn_habilidades = self.crear_boton_resumen("Habilidades", 2)
            
            # Actualizar la fila de botones
            if hasattr(self, 'frame_resumen') and self.frame_resumen.content:
                # Encontrar la fila de botones y actualizarla
                for control in self.frame_resumen.content.controls:
                    if isinstance(control, ft.ResponsiveRow):
                        for row_control in control.controls:
                            if isinstance(row_control, ft.Container):
                                if row_control.col == {"xs": 12, "md": 6}:
                                    contenido = row_control.content
                                    if isinstance(contenido, ft.Row):
                                        contenido.controls = [
                                            self.btn_experiencia,
                                            self.btn_educacion,
                                            self.btn_habilidades,
                                        ]
    
    def crear_boton_resumen(self, texto: str, index: int):
        """Crea un botón de resumen con el estilo apropiado según si está activo"""
        if index == self.current_resumen_index:
            return ft.ElevatedButton(
                texto,
                bgcolor=self.color_primaria,
                color=ft.Colors.WHITE,
                on_click=lambda e: self.cambiar_pagina_resumen(index),
            )
        else:
            return ft.OutlinedButton(
                texto,
                style=ft.ButtonStyle(
                    side=ft.BorderSide(1, self.color_primaria),
                    color=self.color_primaria,
                ),
                on_click=lambda e: self.cambiar_pagina_resumen(index),
            )


ft.app(
    target=lambda page: PortafolioWeb(page),
    view=ft.AppView.WEB_BROWSER,
    assets_dir="assets",
)