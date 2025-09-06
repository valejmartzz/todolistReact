<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Marco Visual de Coordinación para Análisis TIC</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }

        .header {
            text-align: center;
            color: white;
            margin-bottom: 30px;
            background: rgba(255,255,255,0.1);
            padding: 20px;
            border-radius: 15px;
            backdrop-filter: blur(10px);
        }

        .section {
            background: white;
            margin: 20px 0;
            border-radius: 15px;
            overflow: hidden;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            transition: transform 0.3s ease;
        }

        .section:hover {
            transform: translateY(-5px);
        }

        .section-header {
            background: linear-gradient(135deg, #2c3e50, #4a6741);
            color: white;
            padding: 15px 20px;
            font-size: 1.3em;
            font-weight: bold;
            display: flex;
            align-items: center;
        }

        .section-header::before {
            content: "📊";
            margin-right: 10px;
            font-size: 1.5em;
        }

        .section-content {
            padding: 20px;
        }

        .flow-diagram {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin: 20px 0;
            flex-wrap: wrap;
            gap: 15px;
        }

        .flow-step {
            background: linear-gradient(135deg, #3498db, #2980b9);
            color: white;
            padding: 15px 20px;
            border-radius: 10px;
            text-align: center;
            min-width: 150px;
            position: relative;
            flex: 1;
            transition: all 0.3s ease;
        }

        .flow-step:hover {
            transform: scale(1.05);
            box-shadow: 0 5px 15px rgba(52,152,219,0.4);
        }

        .flow-step::after {
            content: "→";
            position: absolute;
            right: -20px;
            color: #3498db;
            font-size: 1.5em;
            font-weight: bold;
        }

        .flow-step:last-child::after {
            display: none;
        }

        .matrix {
            display: grid;
            grid-template-columns: 1fr 1fr 1fr 1fr;
            gap: 10px;
            margin: 20px 0;
            background: #f8f9fa;
            border-radius: 10px;
            padding: 20px;
        }

        .matrix-header {
            background: linear-gradient(135deg, #e74c3c, #c0392b);
            color: white;
            padding: 10px;
            text-align: center;
            font-weight: bold;
            border-radius: 5px;
        }

        .matrix-cell {
            background: white;
            padding: 10px;
            text-align: center;
            border-radius: 5px;
            border-left: 4px solid #3498db;
            transition: all 0.3s ease;
        }

        .matrix-cell:hover {
            background: #e3f2fd;
            transform: scale(1.02);
        }

        .timeline {
            display: flex;
            flex-direction: column;
            position: relative;
            margin: 20px 0;
        }

        .timeline::before {
            content: '';
            position: absolute;
            left: 30px;
            top: 0;
            height: 100%;
            width: 3px;
            background: linear-gradient(to bottom, #3498db, #e74c3c);
        }

        .timeline-item {
            display: flex;
            align-items: center;
            margin: 15px 0;
            position: relative;
        }

        .timeline-icon {
            width: 60px;
            height: 60px;
            background: linear-gradient(135deg, #27ae60, #229954);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5em;
            color: white;
            margin-right: 20px;
            z-index: 2;
        }

        .timeline-content {
            background: white;
            padding: 15px 20px;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            flex: 1;
            border-left: 4px solid #27ae60;
        }

        .metrics-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin: 20px 0;
        }

        .metric-card {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
            transition: transform 0.3s ease;
        }

        .metric-card:hover {
            transform: translateY(-10px);
        }

        .metric-value {
            font-size: 2em;
            font-weight: bold;
            margin-bottom: 5px;
        }

        .tree-diagram {
            display: flex;
            flex-direction: column;
            align-items: center;
            margin: 20px 0;
        }

        .tree-root {
            background: linear-gradient(135deg, #8360c3, #2ebf91);
            color: white;
            padding: 15px 30px;
            border-radius: 10px;
            margin-bottom: 20px;
            font-weight: bold;
        }

        .tree-branches {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            width: 100%;
        }

        .tree-branch {
            background: white;
            border: 3px solid #8360c3;
            padding: 15px;
            border-radius: 10px;
            text-align: center;
            position: relative;
        }

        .tree-branch::before {
            content: '';
            position: absolute;
            top: -15px;
            left: 50%;
            transform: translateX(-50%);
            width: 3px;
            height: 15px;
            background: #8360c3;
        }

        .progress-bar {
            width: 100%;
            background: #ecf0f1;
            border-radius: 20px;
            padding: 3px;
            margin: 10px 0;
        }

        .progress-fill {
            height: 20px;
            background: linear-gradient(90deg, #00c851, #007e33);
            border-radius: 20px;
            transition: width 0.3s ease;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-size: 0.8em;
            font-weight: bold;
        }

        .status-indicators {
            display: flex;
            gap: 10px;
            margin: 10px 0;
            flex-wrap: wrap;
        }

        .status-badge {
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 0.8em;
            font-weight: bold;
        }

        .status-completed { background: #d4edda; color: #155724; }
        .status-progress { background: #fff3cd; color: #856404; }
        .status-pending { background: #f8d7da; color: #721c24; }

        .interactive-tabs {
            display: flex;
            margin-bottom: 20px;
            background: #f8f9fa;
            border-radius: 10px;
            padding: 5px;
        }

        .tab-button {
            flex: 1;
            padding: 10px 15px;
            background: none;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            transition: all 0.3s ease;
            font-weight: bold;
        }

        .tab-button.active {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
        }

        .tab-content {
            display: none;
            padding: 20px;
            background: #f8f9fa;
            border-radius: 10px;
        }

        .tab-content.active {
            display: block;
        }

        .checklist {
            list-style: none;
            margin: 15px 0;
        }

        .checklist li {
            padding: 10px;
            margin: 5px 0;
            background: white;
            border-left: 4px solid #27ae60;
            border-radius: 0 5px 5px 0;
            transition: all 0.3s ease;
            cursor: pointer;
        }

        .checklist li:hover {
            background: #e8f5e8;
            transform: translateX(5px);
        }

        .checklist li::before {
            content: "✅";
            margin-right: 10px;
        }

        @media (max-width: 768px) {
            .flow-diagram {
                flex-direction: column;
            }
            
            .matrix {
                grid-template-columns: 1fr 1fr;
            }
            
            .metrics-grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚀 Marco Visual de Coordinación para Análisis TIC</h1>
            <p>Estructura interactiva para gestionar proyectos tecnológicos exitosos</p>
        </div>

        <!-- SECCIÓN 1: COORDINACIÓN DEL DIÁLOGO -->
        <div class="section">
            <div class="section-header" style="--emoji: '🎯';">
                🎯 Coordinación del Diálogo
            </div>
            <div class="section-content">
                <div class="flow-diagram">
                    <div class="flow-step">
                        <strong>APERTURA</strong><br>
                        Definir objetivos<br>
                        📋 Agenda clara
                    </div>
                    <div class="flow-step">
                        <strong>DESARROLLO</strong><br>
                        Secuencia lógica<br>
                        🔄 Feedback continuo
                    </div>
                    <div class="flow-step">
                        <strong>CIERRE</strong><br>
                        Síntesis<br>
                        ✅ Acciones claras
                    </div>
                </div>
                
                <div class="tree-diagram">
                    <div class="tree-root">
                        💼 Ejemplo: Migración ERP a AWS
                    </div>
                    <div class="tree-branches">
                        <div class="tree-branch">
                            📊 Contexto Actual<br>
                            <small>Sistemas on-premise</small>
                        </div>
                        <div class="tree-branch">
                            🎯 Objetivos<br>
                            <small>Escalabilidad, costos</small>
                        </div>
                        <div class="tree-branch">
                            ⚖️ Alternativas<br>
                            <small>AWS, Azure, GCP</small>
                        </div>
                        <div class="tree-branch">
                            ✅ Decisión<br>
                            <small>Criterios evaluación</small>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- SECCIÓN 2: ORGANIZACIÓN DE IDEAS -->
        <div class="section">
            <div class="section-header">
                🗂️ Organización de Ideas
            </div>
            <div class="section-content">
                <div class="matrix">
                    <div class="matrix-header">Aspecto</div>
                    <div class="matrix-header">🔧 Técnico</div>
                    <div class="matrix-header">💰 Económico</div>
                    <div class="matrix-header">🎯 Estratégico</div>
                    
                    <div class="matrix-cell"><strong>Impacto</strong></div>
                    <div class="matrix-cell">Alto/Medio/Bajo</div>
                    <div class="matrix-cell">ROI Cuantificable</div>
                    <div class="matrix-cell">Largo Plazo</div>
                    
                    <div class="matrix-cell"><strong>Urgencia</strong></div>
                    <div class="matrix-cell">Crítico/Normal</div>
                    <div class="matrix-cell">Presupuesto</div>
                    <div class="matrix-cell">Competitivo</div>
                </div>

                <div class="metrics-grid">
                    <div class="metric-card">
                        <div class="metric-value">🤖</div>
                        <div>IA Atención Cliente</div>
                        <div style="font-size: 0.9em;">Chatbots + NLP</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">40%</div>
                        <div>Reducción Costos</div>
                        <div style="font-size: 0.9em;">Operativos</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">$50K</div>
                        <div>Inversión Inicial</div>
                        <div style="font-size: 0.9em;">ROI 18 meses</div>
                    </div>
                </div>
            </div>
        </div>

        <!-- SECCIÓN 3: PROCESO DE ANÁLISIS -->
        <div class="section">
            <div class="section-header">
                🔄 Proceso de Análisis PDCA
            </div>
            <div class="section-content">
                <div class="timeline">
                    <div class="timeline-item">
                        <div class="timeline-icon">📋</div>
                        <div class="timeline-content">
                            <h3>PLAN - Planificar</h3>
                            <p><strong>Ejemplo:</strong> Digitalización de facturación</p>
                            <div class="progress-bar">
                                <div class="progress-fill" style="width: 100%;">Completado</div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="timeline-item">
                        <div class="timeline-icon">⚡</div>
                        <div class="timeline-content">
                            <h3>DO - Ejecutar</h3>
                            <p><strong>IoT Manufactura:</strong> Sensores en 3 máquinas críticas</p>
                            <div class="progress-bar">
                                <div class="progress-fill" style="width: 75%;">En Progreso 75%</div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="timeline-item">
                        <div class="timeline-icon">📊</div>
                        <div class="timeline-content">
                            <h3>CHECK - Verificar</h3>
                            <p><strong>Resultado:</strong> 25% reducción paradas no programadas</p>
                            <div class="progress-bar">
                                <div class="progress-fill" style="width: 60%;">Análisis 60%</div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="timeline-item">
                        <div class="timeline-icon">🚀</div>
                        <div class="timeline-content">
                            <h3>ACT - Actuar</h3>
                            <p><strong>Escalamiento:</strong> Implementación en toda la planta</p>
                            <div class="progress-bar">
                                <div class="progress-fill" style="width: 30%;">Planificando 30%</div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- SECCIÓN 4: RECOMENDACIONES INTEGRADAS -->
        <div class="section">
            <div class="section-header">
                ⭐ Recomendaciones Integradas
            </div>
            <div class="section-content">
                <h3>🏆 Evaluación BI Platform</h3>
                <div class="matrix">
                    <div class="matrix-header">Criterio</div>
                    <div class="matrix-header">Tableau</div>
                    <div class="matrix-header">Power BI</div>
                    <div class="matrix-header">Qlik Sense</div>
                    
                    <div class="matrix-cell">🎯 Facilidad (25%)</div>
                    <div class="matrix-cell">⭐⭐⭐⭐⭐ 9/10</div>
                    <div class="matrix-cell">⭐⭐⭐⭐ 8/10</div>
                    <div class="matrix-cell">⭐⭐⭐ 7/10</div>
                    
                    <div class="matrix-cell">💰 Costo (20%)</div>
                    <div class="matrix-cell">⭐⭐⭐ 6/10</div>
                    <div class="matrix-cell">⭐⭐⭐⭐⭐ 9/10</div>
                    <div class="matrix-cell">⭐⭐⭐ 7/10</div>
                    
                    <div class="matrix-cell">🔗 Integración (20%)</div>
                    <div class="matrix-cell">⭐⭐⭐⭐ 8/10</div>
                    <div class="matrix-cell">⭐⭐⭐⭐⭐ 9/10</div>
                    <div class="matrix-cell">⭐⭐⭐⭐ 8/10</div>
                </div>

                <div class="tree-diagram" style="margin-top: 30px;">
                    <div class="tree-root">
                        🥇 GANADOR: Power BI
                    </div>
                    <div class="tree-branches">
                        <div class="tree-branch">
                            📅 0-3 meses<br>
                            <small>Capacitación + Setup</small>
                        </div>
                        <div class="tree-branch">
                            📈 3-12 meses<br>
                            <small>Rollout completo</small>
                        </div>
                        <div class="tree-branch">
                            🚀 12+ meses<br>
                            <small>IA Predictiva</small>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- SECCIÓN 5: PREGUNTAS PARA PROFUNDIZAR -->
        <div class="section">
            <div class="section-header">
                🤔 Preguntas para Profundizar
            </div>
            <div class="section-content">
                <div class="interactive-tabs">
                    <button class="tab-button active" onclick="showTab(event, 'tech')">🔧 Técnicas</button>
                    <button class="tab-button" onclick="showTab(event, 'strategic')">🎯 Estratégicas</button>
                    <button class="tab-button" onclick="showTab(event, 'operational')">⚙️ Operativas</button>
                </div>

                <div id="tech" class="tab-content active">
                    <ul class="checklist">
                        <li>¿Qué arquitectura soportará mejor nuestro crecimiento?</li>
                        <li>¿Cómo garantizamos la interoperabilidad?</li>
                        <li>¿Qué estándares de seguridad debemos cumplir?</li>
                        <li>¿Cuál es la escalabilidad máxima requerida?</li>
                    </ul>
                </div>

                <div id="strategic" class="tab-content">
                    <ul class="checklist">
                        <li>¿Cómo esta tecnología diferencia nuestra propuesta?</li>
                        <li>¿Qué capacidades nuevas nos habilita?</li>
                        <li>¿Cómo impacta nuestro modelo de negocio?</li>
                        <li>¿Cuál es la ventaja competitiva a largo plazo?</li>
                    </ul>
                </div>

                <div id="operational" class="tab-content">
                    <ul class="checklist">
                        <li>¿Qué cambios requiere en nuestros procesos?</li>
                        <li>¿Cómo afecta la experiencia del usuario final?</li>
                        <li>¿Qué capacitación necesita nuestro equipo?</li>
                        <li>¿Cuál es el plan de gestión del cambio?</li>
                    </ul>
                </div>
            </div>
        </div>

        <!-- SECCIÓN 6: PRÓXIMOS PASOS -->
        <div class="section">
            <div class="section-header">
                📅 Próximos Pasos Sugeridos
            </div>
            <div class="section-content">
                <h3>🤖 Ejemplo: Implementación RPA</h3>
                
                <div class="timeline">
                    <div class="timeline-item">
                        <div class="timeline-icon">⚡</div>
                        <div class="timeline-content">
                            <h4>Semana 1-2: Inmediatos</h4>
                            <div class="status-indicators">
                                <span class="status-badge status-completed">Equipo formado</span>
                                <span class="status-badge status-progress">Definiendo alcance</span>
                                <span class="status-badge status-pending">Demos pendientes</span>
                            </div>
                        </div>
                    </div>
                    
                    <div class="timeline-item">
                        <div class="timeline-icon">📈</div>
                        <div class="timeline-content">
                            <h4>Mes 1-2: Corto Plazo</h4>
                            <div class="progress-bar">
                                <div class="progress-fill" style="width: 45%;">Selección herramienta 45%</div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="timeline-item">
                        <div class="timeline-icon">🚀</div>
                        <div class="timeline-content">
                            <h4>Mes 3-6: Mediano Plazo</h4>
                            <div class="progress-bar">
                                <div class="progress-fill" style="width: 15%;">Desarrollo primer bot 15%</div>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="metrics-grid" style="margin-top: 30px;">
                    <div class="metric-card">
                        <div class="metric-value">📊</div>
                        <div>Dashboard Métricas</div>
                        <div style="font-size: 0.9em;">Tiempo real</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">📝</div>
                        <div>Reuniones Semanales</div>
                        <div style="font-size: 0.9em;">Seguimiento</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value">🎯</div>
                        <div>KPIs Definidos</div>
                        <div style="font-size: 0.9em;">Medición éxito</div>
                    </div>
                </div>
            </div>
        </div>

        <!-- CHECKLIST FINAL -->
        <div class="section">
            <div class="section-header">
                ✅ Checklist de Coordinación Efectiva
            </div>
            <div class="section-content">
                <div class="tree-branches">
                    <div class="tree-branch">
                        ✅ <strong>Objetivos claros</strong><br>
                        <small>Comunicados a todos</small>
                    </div>
                    <div class="tree-branch">
                        ✅ <strong>Roles definidos</strong><br>
                        <small>Responsabilidades claras</small>
                    </div>
                    <div class="tree-branch">
                        ✅ <strong>Cronograma realista</strong><br>
                        <small>Hitos verificables</small>
                    </div>
                    <div class="tree-branch">
                        ✅ <strong>Canales comunicación</strong><br>
                        <small>Establecidos y funcionando</small>
                    </div>
                    <div class="tree-branch">
                        ✅ <strong>Métricas de éxito</strong><br>
                        <small>Definidas y monitoreadas</small>
                    </div>
                    <div class="tree-branch">
                        ✅ <strong>Gestión riesgos</strong><br>
                        <small>Identificados y mitigados</small>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        function showTab(evt, tabName) {
            var i, tabcontent, tabbuttons;
            
            // Ocultar todo el contenido de las pestañas
            tabcontent = document.getElementsByClassName("tab-content");
            for (i = 0; i < tabcontent.length; i++) {
                tabcontent[i].classList.remove("active");
            }
            
            // Remover la clase active de todos los botones
            tabbuttons = document.getElementsByClassName("tab-button");
            for (i = 0; i < tabbuttons.length; i++) {
                tabbuttons[i].classList.remove("active");
            }
            
            // Mostrar la pestaña actual y marcar el botón como activo
            document.getElementById(tabName).classList.add("active");
            evt.currentTarget.classList.add("active");
        }

        // Animación para las barras de progreso
        window.addEventListener('load', function() {
            const progressBars = document.querySelectorAll('.progress-fill');
            progressBars.forEach(bar => {
                const width = bar.style.width;
                bar.style.width = '0%';
                setTimeout(() => {
                    bar.style.width = width;
                }, 500);
            });
        });

        // Interactividad para elementos del checklist
        document.addEventListener('DOMContentLoaded', function() {
            const checklistItems = document.querySelectorAll('.checklist li');
            checklistItems.forEach(item => {
                item.addEventListener('click', function() {
                    this.style.background = '#d4edda';
                    this.style.borderLeftColor = '#28a745';
                    setTimeout(() => {
                        this.style.background = 'white';
                        this.style.borderLeftColor = '#27ae60';
                    }, 1000);
                });
            });
        });

        // Efecto parallax suave
        window.addEventListener('scroll', function() {
            const sections = document.querySelectorAll('.section');
            const scrolled = window.pageYOffset;
            
            sections.forEach((section, index) => {
                const rate = scrolled * -0.5;
                section.style.transform = `translateY(${rate * 0.1}px)`;
            });
        });
    </script>
</body>
</html>