class Vector3D:
    """A class representing a 3D vector."""
    def __init__(self, x, y, z):
        """Initialize a 3D vector."""
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        if isinstance(other, Vector3D):
            return Vector3D(self.x + other.x, self.y + other.y, self.z + other.z)
        raise TypeError(f"unsupported operand type(s) for +: 'Vector3D' and '{type(other).__name__}'")

    def __sub__(self, other):
        if isinstance(other, Vector3D):
            return Vector3D(self.x - other.x, self.y - other.y, self.z - other.z)
        raise TypeError(f"unsupported operand type(s) for -: 'Vector3D' and '{type(other).__name__}'")

    def __mul__(self, scalar):
        if isinstance(scalar, (int, float)):
            return Vector3D(self.x * scalar, self.y * scalar, self.z * scalar)
        raise TypeError(f"unsupported operand type(s) for *: 'Vector3D' and '{type(scalar).__name__}'")

    def __truediv__(self, scalar):
        if isinstance(scalar, (int, float)):
            if scalar == 0:
                raise ZeroDivisionError("division by zero")
            return Vector3D(self.x / scalar, self.y / scalar, self.z / scalar)
        raise TypeError(f"unsupported operand type(s) for /: 'Vector3D' and '{type(scalar).__name__}'")


def dot(vector1, vector2):
    """Calculate the dot product of two 3D vectors.

    Parameters
    ----------
    vector1 : Vector3D
        The first vector.
    vector2 : Vector3D
        The second vector.
    Returns
    -------
    float
        The dot product of the two vectors.
    """
    if isinstance(vector1, Vector3D) and isinstance(vector2, Vector3D):
        return vector1.x * vector2.x + vector1.y * vector2.y + vector1.z * vector2.z
    raise TypeError(f"dot product requires two Vector3D objects, got {type(vector1).__name__} and {type(vector2).__name__}")

def cross(vector1, vector2):
    """Calculate the cross product of two 3D vectors.

    Parameters
    ----------
    vector1 : Vector3D
        The first vector.
    vector2 : Vector3D
        The second vector.
    Returns
    -------
    Vector3D
        The cross product of the two vectors.
    """
    if isinstance(vector1, Vector3D) and isinstance(vector2, Vector3D):
        return Vector3D(
            vector1.y * vector2.z - vector1.z * vector2.y,
            vector1.z * vector2.x - vector1.x * vector2.z,
            vector1.x * vector2.y - vector1.y * vector2.x,
        )
    raise TypeError(f"cross product requires two Vector3D objects, got {type(vector1).__name__} and {type(vector2).__name__}")
