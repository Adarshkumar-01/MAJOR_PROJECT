import json

from ..database.db import SessionLocal

from ..models.concept import Concept

from scripts.learning_content.variables_content import variables_content
from scripts.learning_content.data_types_content import data_types_content
from scripts.learning_content.loops_content import loops_content

db = SessionLocal()

# =========================
# UPDATE VARIABLES
# =========================

variables = db.query(Concept).filter(

    Concept.topic.ilike("%variable%")
).first()

if variables:

    for key, value in variables_content.items():

        setattr(variables, key, value)

    print("Variables content updated")


# =========================
# UPDATE data types
# =========================
data_types = db.query(Concept).filter(

    Concept.topic.ilike("%data type%")

).first()

if data_types:

    for key, value in data_types_content.items():

        setattr(data_types, key, value)

    print("Data Types content updated")
# =========================
# UPDATE LOOPS
# =========================

loops = db.query(Concept).filter(

    Concept.topic.ilike("%loop%")
).first()

if loops:

    for key, value in loops_content.items():

        setattr(loops, key, value)

    print("Loops content updated")


# =========================
# COMMIT
# =========================

db.commit()

db.close()

print("Learning content seeding completed")