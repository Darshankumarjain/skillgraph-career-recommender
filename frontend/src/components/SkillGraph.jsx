import {
  ReactFlow,
  Background,
  Controls,
  MarkerType,
} from "@xyflow/react";

import "@xyflow/react/dist/style.css";


function SkillGraph({
  graph,
}) {

  if (!graph) {

    return (
      <p>
        No graph data available.
      </p>
    );

  }


  const positions = {

    Person: {
      x: 50,
      y: 300,
    },

    Skill: {
      x: 350,
      y: 100,
    },

    Job: {
      x: 700,
      y: 100,
    },

    Company: {
      x: 1050,
      y: 100,
    },

  };


  const nodeStyles = {

    Person: {
      background: "#dbeafe",
      border: "2px solid #2563eb",
    },

    Skill: {
      background: "#dcfce7",
      border: "2px solid #16a34a",
    },

    Job: {
      background: "#ffedd5",
      border: "2px solid #ea580c",
    },

    Company: {
      background: "#f3e8ff",
      border: "2px solid #9333ea",
    },

  };


  const counters = {
    Person: 0,
    Skill: 0,
    Job: 0,
    Company: 0,
  };


  const nodes = graph.nodes.map(
    (node) => {

      const type = node.type;

      const position =
        positions[type] || {
          x: 0,
          y: 0,
        };

      const index =
        counters[type] || 0;

      counters[type] =
        index + 1;


      return {

        id: node.id,

        position: {
          x: position.x,
          y: position.y + index * 120,
        },

        data: {
          label: node.label,
        },

        style: {

          width: 180,

          padding: 12,

          borderRadius: 10,

          fontWeight: "bold",

          textAlign: "center",

          ...nodeStyles[type],

        },

      };

    }
  );


  const edges = graph.edges.map(
    (edge) => ({

      id: edge.id,

      source: edge.source,

      target: edge.target,

      label: edge.type,

      markerEnd: {
        type: MarkerType.ArrowClosed,
      },

      style: {
        strokeWidth: 1.5,
      },

      labelStyle: {
        fontSize: 11,
        fontWeight: 500,
      },

    })
  );


  return (

    <div>

      {/* LEGEND */}

      <div className="graph-legend">

        <strong>
          Legend
        </strong>

        <span className="legend-person">
          ● Person
        </span>

        <span className="legend-skill">
          ● Skill
        </span>

        <span className="legend-job">
          ● Job
        </span>

        <span className="legend-company">
          ● Company
        </span>

      </div>


      {/* GRAPH */}

      <div
        className="graph-container"
      >

        <ReactFlow
          nodes={nodes}
          edges={edges}
          fitView
        >

          <Background />

          <Controls />

        </ReactFlow>

      </div>

    </div>

  );
}


export default SkillGraph;