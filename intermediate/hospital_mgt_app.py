"""
Scenario: Build a system for managing patients, doctors, appointments, and payments.
Requirements:
Create a Person base class.
Create Doctor and Patient subclasses.
Create an Appointment class.
Allow patients to book appointments.
Allow doctors to view their appointments.
Prevent double booking.
Use composition to connect appointments with patients and doctors.
Use exception handling for invalid appointments.
OOP concepts: Inheritance, composition, encapsulation, abstraction.
Bonus: Add appointment cancellation and payment processing.

Run:  python hospital_management_app.py
Data: hospital_data.json (plain-text JSON, saved automatically)
"""

import json
import os
from abc import ABC, abstractmethod
from datetime import datetime, timedelta

DATA_FILE = "hospital_data.json"


class HospitalError(Exception):
    """Raised when a hospital operation is not allowed."""


# ---------------------------------------------------------------------------
# People: abstraction (ABC) + inheritance
# ---------------------------------------------------------------------------


class Person(ABC):
    def __init__(self, name, phone=""):
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        self._name = name.strip()  # encapsulated: read via property
        self._phone = phone.strip()
        self._appointments = []

    @property
    def name(self):
        return self._name

    @property
    def phone(self):
        return self._phone

    @property
    @abstractmethod
    def role(self):
        """Every subclass must define its role."""

    @property
    def appointments(self):
        return tuple(self._appointments)  # read-only view

    def view_appointments(self):
        return sorted(self._appointments, key=lambda appointment: appointment.start)

    def _add_appointment(self, appointment):
        self._appointments.append(appointment)

    def __str__(self):
        return f"{self.name} ({self.phone or 'no phone'})"


class Doctor(Person):
    def __init__(self, name, specialty, fee, phone=""):
        super().__init__(name, phone)
        if not specialty.strip():
            raise ValueError("Specialty cannot be empty.")
        if fee < 0:
            raise ValueError("Fee cannot be negative.")
        self._specialty = specialty.strip()
        self._fee = float(fee)

    @property
    def role(self):
        return "Doctor"

    @property
    def specialty(self):
        return self._specialty

    @property
    def fee(self):
        return self._fee

    def __str__(self):
        return f"Dr. {self.name} ({self._specialty}, ${self._fee:g})"


class Patient(Person):
    @property
    def role(self):
        return "Patient"


# ---------------------------------------------------------------------------
# Payment: encapsulation + a tiny state machine (pending -> paid -> refunded)
# ---------------------------------------------------------------------------


class Payment:
    METHODS = ("cash", "card", "mobile")

    def __init__(self, amount, status="pending", method=None):
        if amount < 0:
            raise ValueError("Amount cannot be negative.")
        self._amount = float(amount)
        self._status = status
        self._method = method

    @property
    def amount(self):
        return self._amount

    @property
    def status(self):
        return self._status

    @property
    def method(self):
        return self._method

    def pay(self, method):
        if self._status == "paid":
            raise HospitalError("This appointment is already paid.")
        if self._status == "refunded":
            raise HospitalError("A refunded payment cannot be paid again.")
        method = method.strip().lower()
        if method not in self.METHODS:
            raise HospitalError("Payment method must be cash, card, or mobile.")
        self._method = method
        self._status = "paid"

    def refund(self):
        if self._status != "paid":
            raise HospitalError("Only paid appointments can be refunded.")
        self._status = "refunded"


# ---------------------------------------------------------------------------
# Appointment: composition (HAS-A doctor, HAS-A patient, HAS-A payment)
# ---------------------------------------------------------------------------


class Appointment:
    def __init__(
        self, doctor, patient, start, duration=30, status="scheduled", payment=None
    ):
        self.doctor = doctor
        self.patient = patient
        self.start = start
        self.duration = duration
        self.status = status
        self.payment = payment or Payment(doctor.fee)
        doctor._add_appointment(self)
        patient._add_appointment(self)

    @property
    def end(self):
        return self.start + timedelta(minutes=self.duration)

    def cancel(self):
        if self.status == "cancelled":
            raise HospitalError("This appointment is already cancelled.")
        if self.payment.status == "paid":
            self.payment.refund()
        self.status = "cancelled"

    def __str__(self):
        return (
            f"[{self.status}] {self.start:%Y-%m-%d %H:%M} - "
            f"Dr. {self.doctor.name} ({self.doctor.specialty}) with {self.patient.name} - "
            f"Payment: {self.payment.status} (${self.payment.amount:g})"
        )


# ---------------------------------------------------------------------------
# Hospital: manages records and enforces the booking rules
# ---------------------------------------------------------------------------


class Hospital:
    def __init__(self):
        self.doctors = []
        self.patients = []
        self.appointments = []

    def add_doctor(self, name, specialty, fee, phone=""):
        doctor = Doctor(name, specialty, fee, phone)
        self.doctors.append(doctor)
        return doctor

    def add_patient(self, name, phone=""):
        patient = Patient(name, phone)
        self.patients.append(patient)
        return patient

    def book_appointment(self, patient, doctor, start, duration=30):
        if start <= datetime.now():
            raise HospitalError("Appointments must be booked in the future.")

        end = start + timedelta(minutes=duration)
        for person, label in ((doctor, "Doctor"), (patient, "Patient")):
            for appointment in person.appointments:
                if (
                    appointment.status == "scheduled"
                    and start < appointment.end
                    and appointment.start < end
                ):
                    raise HospitalError(
                        f"{label} {person.name} is already booked at that time."
                    )

        appointment = Appointment(doctor, patient, start, duration)
        self.appointments.append(appointment)
        return appointment


# ---------------------------------------------------------------------------
# Persistence: save/load everything as JSON text
# ---------------------------------------------------------------------------


def save_hospital(hospital):
    data = {
        "doctors": [
            {
                "name": doctor.name,
                "specialty": doctor.specialty,
                "fee": doctor.fee,
                "phone": doctor.phone,
            }
            for doctor in hospital.doctors
        ],
        "patients": [
            {"name": patient.name, "phone": patient.phone}
            for patient in hospital.patients
        ],
        "appointments": [
            {
                "doctor": hospital.doctors.index(appointment.doctor),
                "patient": hospital.patients.index(appointment.patient),
                "start": appointment.start.isoformat(timespec="minutes"),
                "duration": appointment.duration,
                "status": appointment.status,
                "payment": {
                    "amount": appointment.payment.amount,
                    "status": appointment.payment.status,
                    "method": appointment.payment.method,
                },
            }
            for appointment in hospital.appointments
        ],
    }
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def load_hospital():
    hospital = Hospital()
    if not os.path.exists(DATA_FILE):
        return hospital

    try:
        with open(DATA_FILE, encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, json.JSONDecodeError) as error:
        print(f"Could not read {DATA_FILE}: {error}")
        return hospital

    for item in data.get("doctors", []):
        hospital.add_doctor(
            item["name"], item["specialty"], item["fee"], item.get("phone", "")
        )

    for item in data.get("patients", []):
        hospital.add_patient(item["name"], item.get("phone", ""))

    for item in data.get("appointments", []):
        doctor = hospital.doctors[item["doctor"]]
        patient = hospital.patients[item["patient"]]
        payment_data = item["payment"]
        payment = Payment(
            payment_data["amount"],
            payment_data["status"],
            payment_data.get("method"),
        )
        appointment = Appointment(
            doctor,
            patient,
            datetime.fromisoformat(item["start"]),
            item.get("duration", 30),
            item.get("status", "scheduled"),
            payment,
        )
        hospital.appointments.append(appointment)

    return hospital


# ---------------------------------------------------------------------------
# Console app
# ---------------------------------------------------------------------------

MENU = """
========= HOSPITAL MANAGEMENT =========
1. Add doctor
2. Add patient
3. List doctors
4. List patients
5. Book appointment
6. View doctor's appointments
7. View all appointments
8. Pay appointment
9. Cancel appointment
0. Exit
=======================================
"""


def ask(prompt):
    return input(prompt).strip()


def choose(items, title):
    if not items:
        print(f"No {title.lower()} available.")
        return None
    print(f"\n{title}:")
    for number, item in enumerate(items, start=1):
        print(f"  {number}. {item}")
    answer = ask("Choose a number (0 to cancel): ")
    if answer.isdigit():
        number = int(answer)
        if 1 <= number <= len(items):
            return items[number - 1]
    print("Nothing selected.")
    return None


def ask_datetime():
    try:
        return datetime.strptime(
            ask("Date and time (YYYY-MM-DD HH:MM): "), "%Y-%m-%d %H:%M"
        )
    except ValueError:
        print("Invalid date/time. Use YYYY-MM-DD HH:MM.")
        return None


def main():
    hospital = load_hospital()
    print("Welcome to the Hospital Management Console!")

    while True:
        print(MENU)
        choice = ask("Choose an option: ")

        try:
            if choice == "0":
                print("Goodbye!")
                return

            if choice == "1":
                doctor = hospital.add_doctor(
                    ask("Doctor name: "),
                    ask("Specialty: "),
                    float(ask("Fee: ")),
                    ask("Phone: "),
                )
                print(f"Added {doctor}")

            elif choice == "2":
                patient = hospital.add_patient(ask("Patient name: "), ask("Phone: "))
                print(f"Added {patient}")

            elif choice == "3":
                if not hospital.doctors:
                    print("No doctors yet.")
                for doctor in hospital.doctors:
                    print(f"- {doctor} | {doctor.phone or 'no phone'}")

            elif choice == "4":
                if not hospital.patients:
                    print("No patients yet.")
                for patient in hospital.patients:
                    print(f"- {patient}")

            elif choice == "5":
                patient = choose(hospital.patients, "Patients")
                if patient is None:
                    continue
                doctor = choose(hospital.doctors, "Doctors")
                if doctor is None:
                    continue
                start = ask_datetime()
                if start is None:
                    continue
                print(f"Booked: {hospital.book_appointment(patient, doctor, start)}")

            elif choice == "6":
                doctor = choose(hospital.doctors, "Doctors")
                if doctor is None:
                    continue
                appointments = doctor.view_appointments()
                if not appointments:
                    print("No appointments for this doctor.")
                for appointment in appointments:
                    print(f"- {appointment}")

            elif choice == "7":
                if not hospital.appointments:
                    print("No appointments yet.")
                for appointment in hospital.appointments:
                    print(f"- {appointment}")

            elif choice == "8":
                unpaid = [
                    a
                    for a in hospital.appointments
                    if a.status == "scheduled" and a.payment.status == "pending"
                ]
                appointment = choose(unpaid, "Unpaid appointments")
                if appointment is None:
                    continue
                appointment.payment.pay(ask("Payment method (cash/card/mobile): "))
                print(f"Paid: {appointment}")

            elif choice == "9":
                active = [a for a in hospital.appointments if a.status == "scheduled"]
                appointment = choose(active, "Scheduled appointments")
                if appointment is None:
                    continue
                appointment.cancel()
                print(f"Cancelled: {appointment}")

            else:
                print("Invalid option.")
                continue

            save_hospital(hospital)
        except HospitalError as error:
            print(f"Error: {error}")
        except ValueError as error:
            print(f"Invalid input: {error}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
