# -> Inteligencia Artificial
# José Gerardo Ruiz García - 23719
# Gerardo André Fernández Cruz - 23763

import random

class Environment:
    def __init__(self):
        # Inicializar temperatura aleatoriamente entre 10 y 35 grados
        self.temperatura_actual = random.uniform(10, 35)
    
    def get_percept(self):
        """Simula los sensores que devuelven la temperatura actual"""
        return self.temperatura_actual
    
    def update(self, action):
        """Modifica la temperatura según la acción del agente"""
        if action == "enfriar":
            self.temperatura_actual -= random.uniform(1, 3)
        elif action == "calentar":
            self.temperatura_actual += random.uniform(1, 3)
        # Si la acción es "esperar", la temperatura cambia ligeramente
        else:
            self.temperatura_actual += random.uniform(-0.5, 0.5)


class Agent:
    def act(self, perception):
        """
        Implementa la lógica f(estado) del agente reflejo simple
        Recibe la percepción (temperatura) y retorna una acción
        """
        temperatura = perception
        
        if temperatura > 25:
            return "enfriar"
        elif temperatura < 18:
            return "calentar"
        else:
            return "esperar"


def main():
    """Ciclo de Percepción/Acción"""
    print("=" * 60)
    print("TERMOSTATO INTELIGENTE")
    print("=" * 60)
    
    # Crear el ambiente y el agente
    environment = Environment()
    agent = Agent()
    
    # Ejecutar 10 iteraciones del ciclo percepción/acción
    for i in range(10):
        print(f"\n--- Iteración {i + 1} ---")
        
        # 1. PERCEPCIÓN: El agente percibe el estado del ambiente
        percepcion = environment.get_percept()
        print(f"Estado actual (Temperatura): {percepcion:.2f}°C")
        
        # 2. ACCIÓN: El agente decide qué hacer basado en la percepción
        accion = agent.act(percepcion)
        print(f"Acción elegida por el agente: {accion}")
        
        # 3. ACTUALIZACIÓN: El ambiente cambia según la acción
        environment.update(accion)
        nuevo_estado = environment.get_percept()
        print(f"Nuevo estado (Temperatura): {nuevo_estado:.2f}°C")
    
    print("\n" + "=" * 60)
    print("Simulación completada")
    print("=" * 60)


if __name__ == "__main__":
    main()
    