# arith_server.py
from __future__ import annotations
from fastmcp import FastMCP

mcp = FastMCP("arith")

def _as_number(x):
    """
    Accept ints/floats or numeric strings; raise clean errors otherwise
    """
    if isinstance(x, (int, float)):
        return float(x)
    if isinstance(x, str):
        try:
            return float(x.strip())
        except ValueError:
            raise ValueError(f"Cannot convert string '{x}' to a number")
    raise TypeError("Expected a number (int/float or numeric string)")

@mcp.tool()
async def add(a: float, b: float) -> float:
    """Return a + b"""
    return _as_number(a) + _as_number(b)

@mcp.tool()
async def subtract(a: float, b: float) -> float:
    """Return a - b"""  
    return _as_number(a) - _as_number(b) 

@mcp.tool()
async def multiply(a: float, b: float) -> float: 
    """Return a * b"""
    return _as_number(a) * _as_number(b)

@mcp.tool()
async def divide(a: float, b: float) -> float:
    """Return a / b. Raises error if b is zero."""
    b_num = _as_number(b)
    if b_num == 0:
        raise ValueError("Cannot divide by zero")
    return _as_number(a) / b_num

@mcp.tool()
async def power(a: float, b: float) -> float:
    """Return a ** b (a raised to the power of b)."""
    return _as_number(a) ** _as_number(b)

@mcp.tool()
async def modulus(a: float, b: float) -> float:
    """Return a % b (remainder of a divided by b)."""
    b_num = _as_number(b)
    if b_num == 0:
        raise ValueError("Cannot take modulus with zero")
    return _as_number(a) % b_num
