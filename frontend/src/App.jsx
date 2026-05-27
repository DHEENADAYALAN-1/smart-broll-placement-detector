import { useEffect, useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [result, setResult] = useState(null);
  const [rejected, setRejected] = useState([]);

  useEffect(() => {
    axios
      .post("http://127.0.0.1:8000/detect", null)
      .then((res) => setResult(res.data))
      .catch((err) => console.error(err));
  }, []);

  const toggleReject = (segmentId) => {
    setRejected((prev) =>
      prev.includes(segmentId)
        ? prev.filter((id) => id !== segmentId)
        : [...prev, segmentId]
    );
  };

  if (!result) {
    return <h2 className="loading">Loading detector results...</h2>;
  }

  const getPlacement = (segmentId) => {
    return result.placements.find((item) => item.segment_id === segmentId);
  };

  const activePlacements = result.placements.filter(
    (item) => !rejected.includes(item.segment_id)
  );

  return (
    <div className="app">
      <h1>Smart B-roll Placement Detector</h1>

      <p className="subtitle">
        Video: {result.title} • Duration: {result.duration_seconds}s
      </p>

      <div className="summary">
        <strong>{activePlacements.length}</strong> active B-roll suggestions out
        of <strong>{result.segments.length}</strong> transcript segments
      </div>
      <p className="rule-note">
  Rule: Suggestions are ranked by visual score, capped at 40% total coverage,
  and separated by at least 3 seconds to avoid back-to-back B-roll.
</p>

      <div className="timeline">
        {result.segments.map((segment) => {
          const placement = getPlacement(segment.id);
          const isSuggested = Boolean(placement);
          const isRejected = rejected.includes(segment.id);

          return (
            <div
              key={segment.id}
              className={`segment ${
                isSuggested ? "selected" : "normal"
              } ${isRejected ? "rejected" : ""}`}
            >
              <div className="segment-header">
                <span>
                  Segment {segment.id} • {segment.start}s - {segment.end}s
                </span>

                {isSuggested && (
                  <button onClick={() => toggleReject(segment.id)}>
                    {isRejected ? "Undo Reject" : "Reject"}
                  </button>
                )}
              </div>

              <p className="text">{segment.text}</p>

              {isSuggested ? (
                <>
                  <p className="badge">✅ Suggested B-roll</p>
                  <p className="reason">
                    <strong>Reason:</strong> {placement.reason}
                  </p>
                  <p className="score">
                    <strong>Score:</strong> {placement.score}
                  </p>
                </>
              ) : (
                <p className="not-selected">No B-roll suggested</p>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
}

export default App;