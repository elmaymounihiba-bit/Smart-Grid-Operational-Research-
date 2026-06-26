import tkinter as tk
from tkinter import ttk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import networkx as nx
import random

# =========================================================================
# APPLICATION PRINCIPALE
# =========================================================================

class MainApplication(tk.Tk):
    """Application Principale - Plateforme de Recherche Opérationnelle"""

    def __init__(self):
        super().__init__()
        self.title("EMI Graph Algorithm Platform v8.0")
        
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        width = int(screen_width * 0.95)
        height = int(screen_height * 0.95)
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.geometry(f"{width}x{height}+{x}+{y}")
        self.configure(bg="#F8FAFC")

        style = ttk.Style()
        style.theme_use('default')
        style.configure('TNotebook', background='#F8FAFC')
        style.configure('TNotebook.Tab', background='#E2E8F0', foreground='#475569', font=("Segoe UI", 10, "bold"), padding=[12, 4])
        style.map('TNotebook.Tab', background=[('selected', '#0F766E')], foreground=[('selected', 'white')])

        self.create_header()
        self.create_main_content()
        self.show_page('home')

    def create_header(self):
        header = tk.Frame(self, bg="#0F172A", height=100)
        header.pack(fill=tk.X)
        header.pack_propagate(False)

        tk.Label(
            header,
            text="⚡ EMI GRAPH ALGORITHM PLATFORM v8.0",
            font=("Segoe UI", 24, "bold"),
            fg="#10B981",
            bg="#0F172A"
        ).pack(pady=(15, 2))

        tk.Label(
            header,
            text="Graph Algorithms & Operational Research Optimization Toolkit",
            font=("Segoe UI", 11),
            fg="#94A3B8",
            bg="#0F172A"
        ).pack()

    def create_main_content(self):
        self.main_frame = tk.Frame(self, bg="#F8FAFC")
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        self.pages = {}
        self.create_home_page()
        self.create_operational_research_page()

    def create_page(self, page_name):
        page = tk.Frame(self.main_frame, bg="#F8FAFC")
        self.pages[page_name] = page
        return page

    def show_page(self, page_name):
        for page in self.pages.values():
            page.pack_forget()
        self.pages[page_name].pack(fill=tk.BOTH, expand=True)

    def create_home_page(self):
        page = self.create_page('home')
        frame = tk.Frame(page, bg="#F8FAFC")
        frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=30)

        info_frame = tk.Frame(frame, bg="white", highlightbackground="#E2E8F0", highlightthickness=1, bd=0, padx=20, pady=15)
        info_frame.pack(fill=tk.X, pady=10)

        tk.Label(info_frame, text="👤 EL MAYMOUNI Hiba", font=("Segoe UI", 14, "bold"), fg="#0F172A", bg="white").pack(anchor="w", pady=4)
        tk.Label(info_frame, text="👨‍🏫 Supervisor: Dr. EL MKHALET MOUNA", font=("Segoe UI", 11), fg="#475569", bg="white").pack(anchor="w", pady=3)
        tk.Label(info_frame, text="🎓 École Mohammadia des Ingénieurs - Département Génie Électrique", font=("Segoe UI", 11), fg="#64748B", bg="white").pack(anchor="w", pady=3)

        tk.Label(frame, text="Select a Graph Algorithm Module:", font=("Segoe UI", 14, "bold"), fg="#0F172A", bg="#F8FAFC").pack(pady=(30, 15))

        btn_container = tk.Frame(frame, bg="#0F766E", bd=0)
        btn_container.pack(fill=tk.X, padx=50, pady=10)

        btn = tk.Button(
            btn_container,
            text="🔗 OPEN OPERATIONAL RESEARCH WORKBENCH",
            command=lambda: self.show_page('operational-research'),
            font=("Segoe UI", 13, "bold"),
            bg="#0F766E",
            fg="white",
            relief="flat",
            cursor="hand2",
            pady=15,
            activebackground="#0D635C",
            activeforeground="white"
        )
        btn.pack(fill=tk.BOTH, expand=True)

    def create_operational_research_page(self):
        page = self.create_page('operational-research')

        nav_frame = tk.Frame(page, bg="white", height=50)
        nav_frame.pack(fill=tk.X, padx=0, pady=0)
        nav_frame.pack_propagate(False)

        tk.Button(
            nav_frame,
            text="🏠 Return to Home Menu",
            command=lambda: self.show_page('home'),
            bg="#334155",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            relief="flat",
            padx=15,
            cursor="hand2"
        ).pack(side=tk.LEFT, padx=15, pady=10)

        header = tk.Frame(page, bg="#0F766E", height=75)
        header.pack(fill=tk.X)
        header.pack_propagate(False)

        tk.Label(
            header,
            text="🔗 OPERATIONAL RESEARCH - OPTIMIZATION METHODS",
            font=("Segoe UI", 16, "bold"),
            fg="white",
            bg="#0F766E"
        ).pack(pady=(12, 2))

        tk.Label(
            header,
            text="Graph Algorithms, Simplex Linear Programming and Transportation Method",
            font=("Segoe UI", 10),
            fg="#CCFBF1",
            bg="#0F766E"
        ).pack()

        control_frame = tk.Frame(page, bg="white", highlightbackground="#E2E8F0", highlightthickness=1, bd=0)
        control_frame.pack(fill=tk.X, padx=15, pady=15, ipady=8)

        self.vertices_var = tk.IntVar(value=10)
        ttk.Label(control_frame, text="Nodes (Vertices):", font=("Segoe UI", 10, "bold"), background="white").pack(side=tk.LEFT, padx=(15, 5))
        tk.Scale(control_frame, from_=5, to=40, orient=tk.HORIZONTAL, variable=self.vertices_var, length=150, bg="white", troughcolor="#F1F5F9", activebackground="#10B981").pack(side=tk.LEFT, padx=5)

        self.density_var = tk.IntVar(value=45)
        ttk.Label(control_frame, text="Network Density (%):", font=("Segoe UI", 10, "bold"), background="white").pack(side=tk.LEFT, padx=(20, 5))
        tk.Scale(control_frame, from_=10, to=100, orient=tk.HORIZONTAL, variable=self.density_var, length=150, bg="white", troughcolor="#F1F5F9", activebackground="#10B981").pack(side=tk.LEFT, padx=5)

        tk.Button(
            control_frame,
            text="⚡ Update Network Topology",
            command=self.refresh_or_graphs,
            bg="#10B981",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=15,
            cursor="hand2"
        ).pack(side=tk.LEFT, padx=30)

        self.or_notebook = ttk.Notebook(page)
        self.or_notebook.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))

        for algo in [
            "Welsh-Powell", "Dijkstra", "Kruskal", "Bellman-Ford", 
            "Ford-Fulkerson", "Simplex Algorithm", "North-West Corner"
        ]:
            self.or_notebook.add(tk.Frame(self.or_notebook, bg="white"), text=algo)

        self.refresh_or_graphs()

    def generate_or_graph(self):
        n = self.vertices_var.get()
        density = self.density_var.get() / 100
        self.or_graph = nx.gnp_random_graph(n, density, seed=42)

        if not nx.is_connected(self.or_graph):
            components = list(nx.connected_components(self.or_graph))
            for i in range(len(components) - 1):
                u = list(components[i])[0]
                v = list(components[i + 1])[0]
                self.or_graph.add_edge(u, v)

        for (u, v) in self.or_graph.edges():
            self.or_graph.edges[u, v]['weight'] = random.randint(1, 15)

    def refresh_or_graphs(self):
        self.generate_or_graph()
        tabs = [self.or_notebook.nametowidget(tab) for tab in self.or_notebook.tabs()]

        for tab in tabs:
            for child in tab.winfo_children():
                child.destroy()

        self.draw_welsh_powell(tabs[0])
        self.draw_dijkstra(tabs[1])
        self.draw_kruskal(tabs[2])
        self.draw_bellman_ford(tabs[3])
        self.draw_ford_fulkerson(tabs[4])
        self.draw_simplex(tabs[5])
        self.draw_north_west(tabs[6])

    def draw_welsh_powell(self, frame):
        sorted_nodes = sorted(self.or_graph.nodes(), key=lambda x: self.or_graph.degree(x), reverse=True)
        coloring = {}
        for node in sorted_nodes:
            neighbor_colors = {coloring[neigh] for neigh in self.or_graph.neighbors(node) if neigh in coloring}
            color = 0
            while color in neighbor_colors: color += 1
            coloring[node] = color

        phase_colors = ['#EF4444', '#3B82F6', '#10B981', '#F59E0B', '#8B5CF6', '#EC4899', '#6366F1']
        node_colors = [phase_colors[coloring[node] % len(phase_colors)] for node in self.or_graph.nodes()]

        fig, ax = plt.subplots(figsize=(10, 4.5), facecolor='white')
        pos = nx.spring_layout(self.or_graph, seed=42)
        nx.draw(self.or_graph, pos, ax=ax, node_color=node_colors, with_labels=True, node_size=350, font_size=8, edge_color='#CBD5E1')
        ax.set_title(f"Welsh-Powell Coloring — Chromatic Number Required: {len(set(coloring.values()))}", fontweight='bold', color="#0F172A")
        ax.axis('off')
        FigureCanvasTkAgg(fig, master=frame).get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    def draw_dijkstra(self, frame):
        distances = {node: float('inf') for node in self.or_graph.nodes()}
        distances[0] = 0
        previous = {node: None for node in self.or_graph.nodes()}
        visited = set()

        while len(visited) < len(self.or_graph.nodes()):
            unvisited = {n: distances[n] for n in self.or_graph.nodes() if n not in visited}
            if not unvisited: break
            curr = min(unvisited, key=unvisited.get)
            if distances[curr] == float('inf'): break
            visited.add(curr)

            for neigh in self.or_graph.neighbors(curr):
                w = self.or_graph.edges[curr, neigh].get('weight', 1)
                if distances[curr] + w < distances[neigh]:
                    distances[neigh] = distances[curr] + w
                    previous[neigh] = curr

        fig, ax = plt.subplots(figsize=(10, 4.5), facecolor='white')
        pos = nx.spring_layout(self.or_graph, seed=42)
        finite_distances = [d for d in distances.values() if d != float('inf')]
        max_d = max(finite_distances) if finite_distances else 1
        node_colors = [plt.cm.YlOrRd(distances[n] / max_d) if distances[n] != float('inf') else '#64748B' for n in self.or_graph.nodes()]

        nx.draw(self.or_graph, pos, ax=ax, node_color=node_colors, with_labels=True, node_size=350, font_size=8, edge_color='#94A3B8')

        target = len(self.or_graph.nodes()) - 1
        if distances[target] != float('inf'):
            path = []
            curr = target
            while curr is not None:
                path.append(curr)
                curr = previous[curr]
            path.reverse()
            nx.draw_networkx_edges(self.or_graph, pos, edgelist=list(zip(path, path[1:])), edge_color='#EF4444', width=3, ax=ax)

        ax.set_title("Dijkstra Shortest Path Solver", fontweight='bold', color="#0F172A")
        ax.axis('off')
        FigureCanvasTkAgg(fig, master=frame).get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    def draw_kruskal(self, frame):
        edges = sorted([(u, v, self.or_graph.edges[u, v]['weight']) for u, v in self.or_graph.edges()], key=lambda x: x[2])
        parent = {n: n for n in self.or_graph.nodes()}

        def find(x):
            if parent[x] != x: parent[x] = find(parent[x])
            return parent[x]

        mst_edges, total_weight = [], 0
        for u, v, w in edges:
            root_u, root_v = find(u), find(v)
            if root_u != root_v:
                parent[root_u] = root_v
                mst_edges.append((u, v))
                total_weight += w

        fig, ax = plt.subplots(figsize=(10, 4.5), facecolor='white')
        pos = nx.spring_layout(self.or_graph, seed=42)
        nx.draw_networkx_nodes(self.or_graph, pos, ax=ax, node_color='#0F766E', node_size=350)
        nx.draw_networkx_labels(self.or_graph, pos, ax=ax, font_size=8, font_color='white')
        nx.draw_networkx_edges(self.or_graph, pos, ax=ax, edge_color='#E2E8F0', alpha=0.4)
        nx.draw_networkx_edges(self.or_graph, pos, edgelist=mst_edges, ax=ax, edge_color='#10B981', width=3)

        ax.set_title(f"Kruskal Minimum Spanning Tree — Total Weight: {total_weight}", fontweight='bold', color="#0F172A")
        ax.axis('off')
        FigureCanvasTkAgg(fig, master=frame).get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    def draw_bellman_ford(self, frame):
        source = 0
        distances = nx.single_source_bellman_ford_path_length(self.or_graph, source, weight='weight')
        fig, ax = plt.subplots(figsize=(10, 4.5), facecolor='white')
        pos = nx.spring_layout(self.or_graph, seed=42)
        labels = {node: f"{node}\nD={distances.get(node, '∞')}" for node in self.or_graph.nodes()}
        nx.draw(self.or_graph, pos, ax=ax, node_color='#F59E0B', labels=labels, node_size=450, font_size=7, edge_color='#CBD5E1')
        edge_labels = nx.get_edge_attributes(self.or_graph, 'weight')
        nx.draw_networkx_edge_labels(self.or_graph, pos, edge_labels=edge_labels, font_size=7, ax=ax)
        ax.set_title("Bellman-Ford Shortest Path Metrics Vectors", fontweight='bold', color="#0F172A")
        ax.axis('off')
        FigureCanvasTkAgg(fig, master=frame).get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    def draw_ford_fulkerson(self, frame):
        directed_graph = nx.DiGraph()
        for u, v, data in self.or_graph.edges(data=True):
            capacity = data.get('weight', 1) * 5
            directed_graph.add_edge(u, v, capacity=capacity)
            directed_graph.add_edge(v, u, capacity=capacity)

        src, snk = 0, len(self.or_graph.nodes()) - 1
        try:
            max_flow_value, flow_dict = nx.maximum_flow(directed_graph, src, snk, capacity='capacity')
        except nx.NetworkXError:
            max_flow_value, flow_dict = 0, {}

        flow_edges = []
        for u in flow_dict:
            for v, flow in flow_dict[u].items():
                if flow > 0 and self.or_graph.has_edge(u, v):
                    flow_edges.append((u, v))

        fig, ax = plt.subplots(figsize=(10, 4.5), facecolor='white')
        pos = nx.spring_layout(self.or_graph, seed=42)
        nx.draw_networkx_nodes(self.or_graph, pos, ax=ax, node_color='#60A5FA', node_size=350)
        nx.draw_networkx_labels(self.or_graph, pos, ax=ax, font_size=8)
        nx.draw_networkx_edges(self.or_graph, pos, ax=ax, edge_color='#E2E8F0')
        nx.draw_networkx_edges(self.or_graph, pos, edgelist=flow_edges, ax=ax, edge_color='#2563EB', width=2.5)
        ax.set_title(f"Ford-Fulkerson Network Maximum Flow Volume: {max_flow_value}", fontweight='bold', color="#0F172A")
        ax.axis('off')
        FigureCanvasTkAgg(fig, master=frame).get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    def simplex_iterations(self, obj_coeffs, constraints_coeffs, rhs_values):
        n_vars = len(obj_coeffs)
        n_constraints = len(rhs_values)

        tableau = np.zeros((n_constraints + 1, n_vars + n_constraints + 1))
        for i in range(n_constraints):
            tableau[i, :n_vars] = constraints_coeffs[i]
            tableau[i, n_vars + i] = 1
            tableau[i, -1] = rhs_values[i]
        tableau[-1, :n_vars] = [-c for c in obj_coeffs]

        iterations = [tableau.copy()]
        pivot_positions = []

        max_iter = 50
        for _ in range(max_iter):
            if np.min(tableau[-1, :-1]) >= -1e-9:
                break
            pivot_col = int(np.argmin(tableau[-1, :-1]))
            ratios = []
            for i in range(n_constraints):
                if tableau[i, pivot_col] > 1e-9:
                    ratios.append(tableau[i, -1] / tableau[i, pivot_col])
                else:
                    ratios.append(np.inf)
            pivot_row = int(np.argmin(ratios))
            if ratios[pivot_row] == np.inf:
                raise ValueError("The linear program model is unbounded.")
            
            pivot = tableau[pivot_row, pivot_col]
            tableau[pivot_row, :] /= pivot
            for i in range(tableau.shape[0]):
                if i != pivot_row:
                    tableau[i, :] -= tableau[i, pivot_col] * tableau[pivot_row, :]
            pivot_positions.append((pivot_row, pivot_col))
            iterations.append(tableau.copy())

        return iterations, pivot_positions

    def draw_simplex(self, frame):
        outer = tk.Frame(frame, bg="white")
        outer.pack(fill=tk.BOTH, expand=True)

        input_panel = tk.Frame(outer, bg="#F1F5F9", relief="flat", width=340)
        input_panel.pack(side=tk.LEFT, fill=tk.Y)
        input_panel.pack_propagate(False)

        tk.Label(input_panel, text="⚙️ Simplex Linear Configuration", font=("Segoe UI", 11, "bold"), fg="#0F172A", bg="#F1F5F9").pack(pady=(10, 2), padx=10, anchor="w")

        size_frame = tk.Frame(input_panel, bg="#F1F5F9")
        size_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(size_frame, text="Variables (2–5):", bg="#F1F5F9").grid(row=0, column=0, sticky="w", pady=2)
        self.simp_nv = tk.IntVar(value=2)
        tk.Spinbox(size_frame, from_=2, to=5, textvariable=self.simp_nv, width=5).grid(row=0, column=1, padx=5, pady=2)

        tk.Label(size_frame, text="Constraints (2–5):", bg="#F1F5F9").grid(row=1, column=0, sticky="w", pady=2)
        self.simp_nc = tk.IntVar(value=3)
        tk.Spinbox(size_frame, from_=2, to=5, textvariable=self.simp_nc, width=5).grid(row=1, column=1, padx=5, pady=2)

        obj_outer_frame = tk.LabelFrame(input_panel, text="Objective Function (Maximize Z)", bg="#F1F5F9", font=("Segoe UI", 9, "bold"), fg="#0F766E")
        obj_outer_frame.pack(fill=tk.X, padx=10, pady=5)
        self.obj_container = tk.Frame(obj_outer_frame, bg="#F1F5F9")
        self.obj_container.pack(padx=5, pady=5, fill="x")

        self.simp_constraints_frame = tk.LabelFrame(input_panel, text="Constraints Coefficients (A·X ≤ B)", bg="#F1F5F9", font=("Segoe UI", 9, "bold"), fg="#0F766E")
        self.simp_constraints_frame.pack(fill=tk.X, padx=10, pady=5)

        self.simp_obj_entries = []
        self.simp_entries = []

        def rebuild_simplex_interface(*_):
            for w in self.obj_container.winfo_children(): w.destroy()
            self.simp_obj_entries.clear()
            
            nv = self.simp_nv.get()
            nc = self.simp_nc.get()
            
            default_obj = ["3", "2", "0", "0", "0"]
            for j in range(nv):
                tk.Label(self.obj_container, text=f"c{j+1}:", bg="#F1F5F9").pack(side=tk.LEFT)
                e = tk.Entry(self.obj_container, width=4)
                e.insert(0, default_obj[j])
                e.pack(side=tk.LEFT, padx=2)
                self.simp_obj_entries.append(e)

            for w in self.simp_constraints_frame.winfo_children(): w.destroy()
            self.simp_entries.clear()

            default_matrix = [
                ["2", "1", "18"],
                ["2", "3", "42"],
                ["3", "1", "24"],
                ["1", "1", "15"],
                ["1", "0", "10"]
            ]

            for i in range(nc):
                row_f = tk.Frame(self.simp_constraints_frame, bg="#F1F5F9")
                row_f.pack(padx=2, pady=2, fill="x")
                tk.Label(row_f, text=f"C{i+1}:", width=3, bg="#F1F5F9").pack(side=tk.LEFT)
                
                line_entries = []
                for j in range(nv):
                    val = default_matrix[i][j] if (i < len(default_matrix) and j < len(default_matrix[i])-1) else "1"
                    e_coeff = tk.Entry(row_f, width=4)
                    e_coeff.insert(0, val)
                    e_coeff.pack(side=tk.LEFT, padx=1)
                    line_entries.append(e_coeff)
                    if j < nv - 1:
                        tk.Label(row_f, text=f"x{j+1}+", bg="#F1F5F9", font=("Segoe UI", 8)).pack(side=tk.LEFT)
                    else:
                        tk.Label(row_f, text=f"x{j+1}≤", bg="#F1F5F9", font=("Segoe UI", 8)).pack(side=tk.LEFT)
                
                b_val = default_matrix[i][-1] if i < len(default_matrix) else "10"
                e_b = tk.Entry(row_f, width=4)
                e_b.insert(0, b_val)
                e_b.pack(side=tk.LEFT, padx=2)
                
                self.simp_entries.append((line_entries, e_b))

        self.simp_nv.trace_add("write", rebuild_simplex_interface)
        self.simp_nc.trace_add("write", rebuild_simplex_interface)
        rebuild_simplex_interface()

        self.simp_error_var = tk.StringVar()
        tk.Label(input_panel, textvariable=self.simp_error_var, fg="red", bg="#F1F5F9", font=("Segoe UI", 8)).pack(padx=10, pady=2)

        tk.Button(input_panel, text="▶ Calculate Simplex Matrix", bg="#0F766E", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", cursor="hand2", command=lambda: self._run_simplex(results_panel)).pack(fill=tk.X, padx=10, pady=10, ipady=4)

        results_panel = tk.Frame(outer, bg="white")
        results_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.after(150, lambda: self._run_simplex(results_panel))

    def _run_simplex(self, results_panel):
        self.simp_error_var.set("")
        try:
            obj_coeffs = [float(e.get()) for e in self.simp_obj_entries]
            constraints_coeffs = []
            rhs_values = []
            for line_entries, e_b in self.simp_entries:
                constraints_coeffs.append([float(e.get()) for e in line_entries])
                rhs_values.append(float(e_b.get()))
        except ValueError:
            self.simp_error_var.set("❌ Invalid Numeric Format Entries.")
            return

        for w in results_panel.winfo_children(): w.destroy()

        try:
            iterations, pivots = self.simplex_iterations(obj_coeffs, constraints_coeffs, rhs_values)
        except ValueError as e:
            tk.Label(results_panel, text=str(e), fg="red", bg="white", font=("Segoe UI", 11)).pack(pady=20)
            return

        nv = len(obj_coeffs)
        nc = len(rhs_values)
        columns = [f"x{j+1}" for j in range(nv)] + [f"s{i+1}" for i in range(nc)] + ["RHS"]
        
        left_right = tk.Frame(results_panel, bg="white")
        left_right.pack(fill=tk.BOTH, expand=True)

        left_frame = tk.Frame(left_right, bg="white")
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        right_frame = tk.Frame(left_right, bg="white", width=380)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5, pady=5)

        notebook = ttk.Notebook(left_frame)
        notebook.pack(fill=tk.BOTH, expand=True)

        for idx, tableau in enumerate(iterations):
            tab = tk.Frame(notebook, bg="white")
            notebook.add(tab, text=f"Iter {idx}")
            tree = ttk.Treeview(tab, columns=columns, show="headings", height=nc+2)
            for col in columns:
                tree.heading(col, text=col); tree.column(col, anchor="center", width=55)
            for i, row in enumerate(tableau):
                tree.insert("", "end", values=[f"{v:.2f}" for v in row], tags=("zrow" if i == nc else "normal",))
            tree.tag_configure("zrow", background="#DCFCE7")
            tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        final = iterations[-1]
        z_val = final[-1, -1]
        
        opt_text = "Optimal Solution: "
        for j in range(nv):
            col_data = final[:-1, j]
            if np.count_nonzero(np.isclose(col_data, 1)) == 1 and np.count_nonzero(np.isclose(col_data, 0)) == len(col_data) - 1:
                row_idx = int(np.argmax(np.isclose(col_data, 1)))
                val = final[row_idx, -1]
            else:
                val = 0.0
            opt_text += f"x{j+1}={val:.2f} | "
        opt_text += f"Zmax={z_val:.2f}"

        tk.Label(left_frame, text=f"✅ {opt_text}", font=("Segoe UI", 10, "bold"), fg="#0F766E", bg="white").pack(anchor="w", pady=5)

        fig, ax = plt.subplots(figsize=(5, 4), dpi=100)
        if nv == 2:
            xp = np.linspace(0, max(rhs_values)*1.5, 200)
            ys = []
            for coeffs, b in zip(constraints_coeffs, rhs_values):
                if coeffs[1] > 0:
                    yc = (b - coeffs[0] * xp) / coeffs[1]
                    ax.plot(xp, yc, label=f"{coeffs[0]}x1+{coeffs[1]}x2≤{b}")
                    ys.append(yc)
            if ys:
                ax.fill_between(xp, 0, np.maximum(0, np.minimum.reduce(ys)), alpha=0.15, color="#10B981", label="Feasible Space")
            ax.set_xlim(0, max(rhs_values)); ax.set_ylim(0, max(rhs_values))
            ax.set_xlabel("x1"); ax.set_ylabel("x2")
            ax.legend(fontsize=7)
            ax.grid(True, alpha=0.2)
            ax.set_title("Simplex Convex Polytope Space (2D)", fontname="Segoe UI", fontsize=10, fontweight="bold")
        else:
            ax.text(0.5, 0.5, "Graph available only\nfor 2 decision variables.", ha='center', va='center', color="#64748B", fontsize=11)
            ax.axis('off')
            
        FigureCanvasTkAgg(fig, master=right_frame).get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def north_west_corner_method(self):
        supply = [20, 30, 25]
        demand = [10, 25, 20, 20]
        costs = np.array([
            [8, 6, 10, 9],
            [9, 12, 13, 7],
            [14, 9, 16, 5]
        ], dtype=float)

        allocation = np.zeros_like(costs)
        rem_supply = supply.copy()
        rem_demand = demand.copy()
        steps = []

        i, j = 0, 0
        while i < len(rem_supply) and j < len(rem_demand):
            quantity = min(rem_supply[i], rem_demand[j])
            allocation[i, j] = quantity
            steps.append(f"Step [{i+1},{j+1}]: Allocate {quantity} units. Row {i+1} Rem={rem_supply[i]-quantity}, Col {j+1} Rem={rem_demand[j]-quantity}")
            
            rem_supply[i] -= quantity
            rem_demand[j] -= quantity

            if rem_supply[i] == 0 and i < len(rem_supply) - 1: i += 1
            elif rem_demand[j] == 0 and j < len(rem_demand) - 1: j += 1
            else: break

        return supply, demand, costs, allocation, steps, float(np.sum(allocation * costs))

    def draw_north_west(self, frame):
        container = tk.Frame(frame, bg="white")
        container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        tk.Label(container, text="Transportation Problem Matrix Optimization Framework", font=("Segoe UI", 12, "bold"), fg="#0F172A", bg="white").pack(anchor="w", pady=(0,5))
        supply, demand, costs, allocation, steps, total_cost = self.north_west_corner_method()

        content_split = tk.Frame(container, bg="white")
        content_split.pack(fill=tk.BOTH, expand=True, pady=10)

        table_frame = tk.Frame(content_split, bg="white")
        table_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        cols = ["Origin/Dest"] + [f"D{j+1}" for j in range(len(demand))] + ["Supply"]
        tree = ttk.Treeview(table_frame, columns=cols, show="headings", height=5)
        for c in cols:
            tree.heading(c, text=c); tree.column(c, anchor="center", width=85)
        
        for i in range(len(supply)):
            row_data = [f"Source {i+1}"]
            for j in range(len(demand)):
                alloc = allocation[i, j]
                row_data.append(f"{alloc:.0f} (Cost:{costs[i,j]:.0f})" if alloc > 0 else f"- [c:{costs[i,j]:.0f}]")
            row_data.append(str(supply[i]))
            tree.insert("", "end", values=row_data)
        
        demand_row = ["Demand"] + [str(d) for d in demand] + [""]
        tree.insert("", "end", values=demand_row, tags=("total",))
        tree.tag_configure("total", background="#F1F5F9", font=("Segoe UI", 9, "bold"))
        tree.pack(fill=tk.X, pady=10)

        tk.Label(table_frame, text=f"💰 Total Operational Cost Matrix Solution = {total_cost:.2f}", font=("Segoe UI", 12, "bold"), fg="#0F766E", bg="white").pack(anchor="w", pady=10)

        steps_frame = tk.LabelFrame(content_split, text="Algorithmic Walkthrough Execution Trace", bg="#F8FAFC", font=("Segoe UI", 9, "bold"))
        steps_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(15, 0))

        scrollbar = ttk.Scrollbar(steps_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        log_box = tk.Listbox(steps_frame, bd=0, bg="#F8FAFC", font=("Consolas", 9), yscrollcommand=scrollbar.set)
        log_box.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        scrollbar.config(command=log_box.yview)

        for step in steps:
            log_box.insert(tk.END, f" {step}")

if __name__ == "__main__":
    app = MainApplication()
    app.mainloop()
