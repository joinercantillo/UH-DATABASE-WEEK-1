from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import black

ENTITY_BOX_WIDTH = 260
ENTITY_BOX_HEIGHT = 120

entities = {
    "Paciente": [
        "PK PacienteID : INT",
        "Nombre : VARCHAR(100)",
        "Apellido : VARCHAR(100)",
        "FechaNacimiento : DATE",
        "Sexo : CHAR(1)",
        "Telefono : VARCHAR(20)",
        "Email : VARCHAR(150)",
        "Direccion : VARCHAR(200)",
        "TipoSangre : VARCHAR(5)",
        "FechaRegistro : DATE",
    ],
    "Especialidad": [
        "PK EspecialidadID : INT",
        "NombreEspecialidad : VARCHAR(100)",
    ],
    "Medico": [
        "PK MedicoID : INT",
        "Nombre : VARCHAR(100)",
        "Apellido : VARCHAR(100)",
        "FK EspecialidadID : INT",
        "Telefono : VARCHAR(20)",
        "Email : VARCHAR(150)",
        "Estado : VARCHAR(40)",
        "FechaContratacion : DATE",
    ],
    "Cita": [
        "PK CitaID : INT",
        "FK PacienteID : INT",
        "FK MedicoID : INT",
        "FechaHora : DATETIME",
        "Motivo : VARCHAR(250)",
        "EstadoCita : VARCHAR(30)",
        "FechaRegistro : DATETIME",
    ],
    "Diagnostico": [
        "PK DiagnosticoID : INT",
        "FK CitaID : INT",
        "FechaDiagnostico : DATE",
        "DiagnosticoDescripcion : VARCHAR(250)",
        "Notas : VARCHAR(400)",
        "Tratamiento : VARCHAR(300)",
        "RequiereSeguimiento : BOOLEAN",
    ],
}

relations = [
    ("Paciente", "Cita", "1", "N", "Paciente 1:N Cita"),
    ("Medico", "Cita", "1", "N", "Medico 1:N Cita"),
    ("Especialidad", "Medico", "1", "N", "Especialidad 1:N Medico"),
    ("Cita", "Diagnostico", "1", "N", "Cita 1:N Diagnostico"),
]

positions = {
    "Paciente": (60, 520),
    "Especialidad": (360, 520),
    "Medico": (360, 320),
    "Cita": (60, 220),
    "Diagnostico": (360, 120),
}


def draw_entity_box(c, x, y, name, lines):
    c.rect(x, y, ENTITY_BOX_WIDTH, ENTITY_BOX_HEIGHT, stroke=1, fill=0)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(x + 8, y + ENTITY_BOX_HEIGHT - 18, name)
    c.setFont("Helvetica", 10)
    line_y = y + ENTITY_BOX_HEIGHT - 34
    for line in lines:
        c.drawString(x + 8, line_y, line)
        line_y -= 12


def draw_relation(c, start, end, label):
    start_x = start[0] + ENTITY_BOX_WIDTH / 2
    start_y = start[1]
    end_x = end[0] + ENTITY_BOX_WIDTH / 2
    end_y = end[1] + ENTITY_BOX_HEIGHT
    c.line(start_x, start_y, end_x, end_y)
    mid_x = (start_x + end_x) / 2
    mid_y = (start_y + end_y) / 2
    c.setFont("Helvetica", 9)
    c.drawString(mid_x - len(label) * 1.8, mid_y + 6, label)


def create_der_pdf():
    c = canvas.Canvas("DER.pdf", pagesize=letter)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(40, 740, "Modelo Conceptual - DER para Hospital Vida Sana")

    c.setFont("Helvetica", 11)
    c.drawString(40, 720, "Entidades, atributos y relaciones normalizadas hasta 3FN")

    for entity, lines in entities.items():
        x, y = positions[entity]
        draw_entity_box(c, x, y, entity, lines)

    draw_relation(c, positions["Paciente"], positions["Cita"], "1:N")
    draw_relation(c, positions["Medico"], positions["Cita"], "1:N")
    draw_relation(c, positions["Especialidad"], positions["Medico"], "1:N")
    draw_relation(c, positions["Cita"], positions["Diagnostico"], "1:N")

    c.setFont("Helvetica-Oblique", 10)
    c.drawString(40, 40, "Claves primarias (PK) y claves foráneas (FK) identifican integridad referencial."
                 )
    c.save()


def create_relational_pdf():
    c = canvas.Canvas("ModeloRelacional.pdf", pagesize=letter)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(40, 740, "Modelo Relacional Normalizado para Hospital Vida Sana")

    c.setFont("Helvetica", 11)
    c.drawString(40, 720, "Tablas relacionales con tipos de datos y restricciones de integridad")

    y = 680
    for entity, lines in entities.items():
        c.setFont("Helvetica-Bold", 13)
        c.drawString(40, y, entity)
        y -= 16
        c.setFont("Helvetica", 10)
        for line in lines:
            c.drawString(60, y, f"- {line}")
            y -= 14
        y -= 8
        if y < 120:
            c.showPage()
            y = 720

    c.setFont("Helvetica-Bold", 12)
    c.drawString(40, y, "Relaciones y restricciones")
    y -= 18
    c.setFont("Helvetica", 10)
    c.drawString(60, y, "- Paciente 1:N Cita: cada cita pertenece a un solo paciente.")
    y -= 14
    c.drawString(60, y, "- Medico 1:N Cita: cada cita asigna un solo médico.")
    y -= 14
    c.drawString(60, y, "- Especialidad 1:N Medico: cada médico tiene una especialidad definida.")
    y -= 14
    c.drawString(60, y, "- Cita 1:N Diagnostico: una cita puede generar múltiples diagnósticos.")

    c.save()


if __name__ == "__main__":
    create_der_pdf()
    create_relational_pdf()
