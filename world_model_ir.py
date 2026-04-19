class WorldModelIR:
    """
    Minimal simulation substrate for:
    - geometry
    - kinematics
    - simple physics
    """

    def __init__(self):

        # object state
        self.objects = {}

        # global physics params
        self.gravity = [0, -9.8, 0]

        self.time = 0

    # =====================================================
    # OBJECT MANAGEMENT
    # =====================================================
    def create_object(self, name, position=None, mass=1.0):

        self.objects[name] = {
            "position": position or [0.0, 0.0, 0.0],
            "velocity": [0.0, 0.0, 0.0],
            "force": [0.0, 0.0, 0.0],
            "mass": mass
        }

    # =====================================================
    # APPLY FORCE
    # =====================================================
    def apply_force(self, name, force):

        obj = self.objects.get(name)
        if not obj:
            return

        obj["force"][0] += force[0]
        obj["force"][1] += force[1]
        obj["force"][2] += force[2]

    # =====================================================
    # STEP PHYSICS
    # =====================================================
    def step(self, dt=0.1):

        for obj in self.objects.values():

            # gravity
            fx = obj["force"][0] + self.gravity[0] * obj["mass"]
            fy = obj["force"][1] + self.gravity[1] * obj["mass"]
            fz = obj["force"][2] + self.gravity[2] * obj["mass"]

            # acceleration
            ax = fx / obj["mass"]
            ay = fy / obj["mass"]
            az = fz / obj["mass"]

            # velocity update
            obj["velocity"][0] += ax * dt
            obj["velocity"][1] += ay * dt
            obj["velocity"][2] += az * dt

            # position update
            obj["position"][0] += obj["velocity"][0] * dt
            obj["position"][1] += obj["velocity"][1] * dt
            obj["position"][2] += obj["velocity"][2] * dt

            # reset forces
            obj["force"] = [0.0, 0.0, 0.0]

        self.time += dt

    # =====================================================
    # SIMPLE COLLISION (BOUNDARY)
    # =====================================================
    def clamp_ground(self, y=0.0):

        for obj in self.objects.values():

            if obj["position"][1] < y:

                obj["position"][1] = y
                obj["velocity"][1] *= -0.5  # bounce damping

    # =====================================================
    # READ STATE
    # =====================================================
    def snapshot(self):

        return {
            "time": self.time,
            "objects": self.objects
        }