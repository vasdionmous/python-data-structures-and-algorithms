import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "data-structures"))

from graphs import Graph


print("Create the graph")
my_graph = Graph()
my_graph.add_vertex("A")
my_graph.add_vertex("B")
my_graph.add_vertex("C")
my_graph.add_vertex("D")
my_graph.print_graph()

print("\nAdd an edge")
my_graph.add_edge("A", "B")
my_graph.print_graph()

print("\nRemove an edge")
my_graph.remove_edge("A", "B")
my_graph.print_graph()

print("\nAdd multiple edges")
my_graph.add_edge("A", "B")
my_graph.add_edge("A", "C")
my_graph.add_edge("A", "D")
my_graph.add_edge("B", "C")
my_graph.print_graph()

print("\nRemove vertex C")
my_graph.remove_vertex("C")
my_graph.print_graph()
