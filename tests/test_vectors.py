from __future__ import annotations

import pytest

from vectors3d_ms.vectors import Vector3D, cross, dot


class TestVector3D:
    def test_init_with_values(self):
        v = Vector3D(1.0, 2.0, 3.0)
        assert v.x == 1.0
        assert v.y == 2.0
        assert v.z == 3.0

    def test_add_vectors(self):
        v1 = Vector3D(1.0, 2.0, 3.0)
        v2 = Vector3D(4.0, 5.0, 6.0)
        result = v1 + v2
        assert result.x == 5.0
        assert result.y == 7.0
        assert result.z == 9.0

    def test_add_invalid_type(self):
        v = Vector3D(1.0, 2.0, 3.0)
        with pytest.raises(TypeError):
            v + "invalid"  # type: ignore[operator]

    def test_sub_vectors(self):
        v1 = Vector3D(4.0, 5.0, 6.0)
        v2 = Vector3D(1.0, 2.0, 3.0)
        result = v1 - v2
        assert result.x == 3.0
        assert result.y == 3.0
        assert result.z == 3.0

    def test_sub_invalid_type(self):
        v = Vector3D(1.0, 2.0, 3.0)
        with pytest.raises(TypeError):
            v - 5  # type: ignore[operator]

    def test_mul_scalar(self):
        v = Vector3D(1.0, 2.0, 3.0)
        result = v * 2
        assert result.x == 2.0
        assert result.y == 4.0
        assert result.z == 6.0

    def test_mul_float_scalar(self):
        v = Vector3D(1.0, 2.0, 3.0)
        result = v * 2.5
        assert result.x == 2.5
        assert result.y == 5.0
        assert result.z == 7.5

    def test_mul_invalid_type(self):
        v = Vector3D(1.0, 2.0, 3.0)
        with pytest.raises(TypeError):
            v * "invalid"  # type: ignore[operator]

    def test_truediv_scalar(self):
        v = Vector3D(2.0, 4.0, 6.0)
        result = v / 2
        assert result.x == 1.0
        assert result.y == 2.0
        assert result.z == 3.0

    def test_truediv_float_scalar(self):
        v = Vector3D(1.0, 2.0, 3.0)
        result = v / 2.0
        assert result.x == 0.5
        assert result.y == 1.0
        assert result.z == 1.5

    def test_truediv_zero(self):
        v = Vector3D(1.0, 2.0, 3.0)
        with pytest.raises(ZeroDivisionError):
            v / 0

    def test_truediv_invalid_type(self):
        v = Vector3D(1.0, 2.0, 3.0)
        with pytest.raises(TypeError):
            v / "invalid"  # type: ignore[operator]


class TestDotProduct:
    def test_dot_product(self):
        v1 = Vector3D(1.0, 2.0, 3.0)
        v2 = Vector3D(4.0, 5.0, 6.0)
        result = dot(v1, v2)
        assert result == 32.0  # 1*4 + 2*5 + 3*6

    def test_dot_product_zero_vector(self):
        v1 = Vector3D(1.0, 2.0, 3.0)
        v2 = Vector3D(0.0, 0.0, 0.0)
        result = dot(v1, v2)
        assert result == 0.0

    def test_dot_product_invalid_type(self):
        v1 = Vector3D(1.0, 2.0, 3.0)
        with pytest.raises(TypeError):
            dot(v1, "invalid")  # type: ignore[arg-type]


class TestCrossProduct:
    def test_cross_product(self):
        v1 = Vector3D(1.0, 0.0, 0.0)
        v2 = Vector3D(0.0, 1.0, 0.0)
        result = cross(v1, v2)
        assert result.x == 0.0
        assert result.y == 0.0
        assert result.z == 1.0

    def test_cross_product_general(self):
        v1 = Vector3D(1.0, 2.0, 3.0)
        v2 = Vector3D(4.0, 5.0, 6.0)
        result = cross(v1, v2)
        assert result.x == -3.0  # 2*6 - 3*5
        assert result.y == 6.0  # 3*4 - 1*6
        assert result.z == -3.0  # 1*5 - 2*4

    def test_cross_product_parallel_vectors(self):
        v1 = Vector3D(1.0, 2.0, 3.0)
        v2 = Vector3D(2.0, 4.0, 6.0)
        result = cross(v1, v2)
        assert result.x == 0.0
        assert result.y == 0.0
        assert result.z == 0.0

    def test_cross_product_invalid_type(self):
        v1 = Vector3D(1.0, 2.0, 3.0)
        with pytest.raises(TypeError):
            cross(v1, 42)  # type: ignore[arg-type]
