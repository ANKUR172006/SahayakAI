import React, { useEffect, useState } from 'react';
import './ExplanationPanel.css';

const ExplanationPanel = ({
  analysisResult,
  showPauseReflect,
  onConfirm,
  onCancel,
  pendingMessage,
  language
}) => {
  const [pauseSecondsLeft, setPauseSecondsLeft] = useState(0);

  useEffect(() => {
    if (!showPauseReflect || !analysisResult) return;
    const sec = Number(analysisResult.micro_pause_seconds || 0);
    setPauseSecondsLeft(sec);
  }, [showPauseReflect, analysisResult]);

  useEffect(() => {
    if (pauseSecondsLeft <= 0) return;
    const t = setTimeout(() => setPauseSecondsLeft((s) => Math.max(0, s - 1)), 1000);
    return () => clearTimeout(t);
  }, [pauseSecondsLeft]);

  if (!analysisResult && !showPauseReflect) {
    return (
      <div className="explanation-panel">
        <div className="panel-header">
          <h3>📊 AI Analysis</h3>
        </div>
        <div className="panel-content">
          <p className="placeholder-text">
            Send a message to see real-time AI analysis including sentiment detection, toxicity checks, and cyber safety insights.
          </p>
        </div>
      </div>
    );
  }

  if (showPauseReflect) {
    return (
      <div className="explanation-panel pause-reflect-active">
        <div className="panel-header warning">
          <h3>⏸️ Pause & Reflect</h3>
        </div>
        <div className="panel-content">
          <div className="warning-box">
            <p className="warning-text">
              Your message has been flagged for potential concerns. Before sending, please consider:
            </p>

            {analysisResult.conflict && (
              <div className="concern-item">
                <strong>🧯 Conflict Risk (trend-based):</strong>
                <p>
                  Risk Band: <strong>{analysisResult.conflict.risk_band.toUpperCase()}</strong> | Score:{" "}
                  <strong>{analysisResult.conflict.conflict_risk_score}</strong>
                </p>
                {analysisResult.conflict.reasons?.length > 0 && (
                  <ul>
                    {analysisResult.conflict.reasons.slice(0, 3).map((r, idx) => (
                      <li key={idx}>{r}</li>
                    ))}
                  </ul>
                )}
              </div>
            )}
            
            {analysisResult.toxicity.is_toxic && (
              <div className="concern-item">
                <strong>⚠️ Toxicity Detected:</strong>
                <ul>
                  {analysisResult.toxicity.reasons.map((reason, idx) => (
                    <li key={idx}>{reason}</li>
                  ))}
                </ul>
                <p className="risk-level">Risk Level: <span className={`risk-${analysisResult.toxicity.risk_level}`}>
                  {analysisResult.toxicity.risk_level.toUpperCase()}
                </span></p>
              </div>
            )}
            
            {analysisResult.threat.is_threat && (
              <div className="concern-item">
                <strong>🔒 Cyber Threat Detected:</strong>
                <ul>
                  {analysisResult.threat.reasons.map((reason, idx) => (
                    <li key={idx}>{reason}</li>
                  ))}
                </ul>
              </div>
            )}
            
            {(analysisResult.sentiment.sentiment === 'angry' || analysisResult.sentiment.sentiment === 'distressed' || analysisResult.sentiment.sentiment === 'panic') && (
              <div className="concern-item">
                <strong>😔 Emotional State:</strong>
                <p>You're feeling {analysisResult.sentiment.emotional_state}. Consider taking a moment before responding.</p>
              </div>
            )}

            {analysisResult.nudges?.rewrite_preview && (
              <div className="concern-item">
                <strong>🕊️ Rewrite Preview:</strong>
                <p className="rewrite-preview">“{analysisResult.nudges.rewrite_preview}”</p>
              </div>
            )}

            {analysisResult.crisis?.active && (
              <div className="concern-item crisis">
                <strong>🆘 Crisis Mode (non‑medical):</strong>
                <p>This looks high-intensity. Here are immediate grounding steps and safety resources.</p>
                <ul>
                  {analysisResult.crisis.steps?.slice(0, 3).map((s, idx) => (
                    <li key={idx}>{s}</li>
                  ))}
                </ul>
              </div>
            )}
            
            <div className="action-buttons">
              <button className="btn-rephrase" onClick={onCancel}>
                ✏️ Get Peaceful Rephrasing
              </button>
              <button className="btn-confirm" onClick={onConfirm} disabled={pauseSecondsLeft > 0}>
                {pauseSecondsLeft > 0 ? `Wait ${pauseSecondsLeft}s…` : 'Send Anyway'}
              </button>
            </div>
            {pauseSecondsLeft > 0 && (
              <p className="micro-pause-note">
                Micro‑pause active to reduce escalation. You’ll be able to send after the countdown.
              </p>
            )}
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="explanation-panel">
      <div className="panel-header">
        <h3>📊 AI Analysis</h3>
      </div>
      <div className="panel-content">
        {/* Peace / Conflict Dashboard */}
        {analysisResult.peace && analysisResult.conflict && (
          <div className="analysis-section">
            <h4>🕊️ PeaceTech Dashboard</h4>
            <div className="dash-grid">
              <div className="dash-card">
                <div className="dash-title">Digital Peace Score</div>
                <div className="dash-value">{(analysisResult.peace.peace_score * 100).toFixed(0)}%</div>
              </div>
              <div className="dash-card">
                <div className="dash-title">Conflict Risk</div>
                <div className="dash-value">{analysisResult.conflict.risk_band.toUpperCase()}</div>
                <div className="dash-sub">{analysisResult.conflict.conflict_risk_score}</div>
              </div>
            </div>
          </div>
        )}

        {/* Sentiment Analysis */}
        <div className="analysis-section">
          <h4>😊 Sentiment Analysis</h4>
          <div className="sentiment-display">
            <span className={`sentiment-badge sentiment-${analysisResult.sentiment.sentiment}`}>
              {analysisResult.sentiment.sentiment.toUpperCase()}
            </span>
            <span className="confidence">
              Confidence: {(analysisResult.sentiment.confidence * 100).toFixed(1)}%
            </span>
          </div>
          <p className="explanation-text">
            Emotional State: <strong>{analysisResult.sentiment.emotional_state}</strong>
          </p>
          {analysisResult.stress && (
            <p className="explanation-text">
              Stress Score (PoC): <strong>{(analysisResult.stress.stress_score * 100).toFixed(0)}%</strong>
            </p>
          )}
        </div>

        {/* Toxicity Detection */}
        <div className="analysis-section">
          <h4>🛡️ Toxicity Detection</h4>
          <div className={`status-badge ${analysisResult.toxicity.is_toxic ? 'toxic' : 'safe'}`}>
            {analysisResult.toxicity.is_toxic ? '⚠️ Potentially Harmful' : '✅ Safe'}
          </div>
          {analysisResult.toxicity.is_toxic && (
            <div className="reasons-list">
              <strong>Concerns:</strong>
              <ul>
                {analysisResult.toxicity.reasons.map((reason, idx) => (
                  <li key={idx}>{reason}</li>
                ))}
              </ul>
              <p className="risk-level">
                Risk Level: <span className={`risk-${analysisResult.toxicity.risk_level}`}>
                  {analysisResult.toxicity.risk_level.toUpperCase()}
                </span>
              </p>
            </div>
          )}
        </div>

        {/* Cyber Threat Detection */}
        <div className="analysis-section">
          <h4>🔒 Cyber Safety</h4>
          <div className={`status-badge ${analysisResult.threat.is_threat ? 'threat' : 'safe'}`}>
            {analysisResult.threat.is_threat ? '⚠️ Threat Detected' : '✅ Safe'}
          </div>
          {analysisResult.threat.is_threat && (
            <div className="reasons-list">
              <strong>Threat Types:</strong>
              <ul>
                {analysisResult.threat.threat_types.map((type, idx) => (
                  <li key={idx}>{type.replace('_', ' ').toUpperCase()}</li>
                ))}
              </ul>
              {analysisResult.threat.recommendations && analysisResult.threat.recommendations.length > 0 && (
                <div className="recommendations">
                  <strong>Recommendations:</strong>
                  <ul>
                    {analysisResult.threat.recommendations.slice(0, 3).map((rec, idx) => (
                      <li key={idx}>{rec}</li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          )}
        </div>

        {/* Suggestions */}
        {analysisResult.suggestions && analysisResult.suggestions.length > 0 && (
          <div className="analysis-section">
            <h4>💡 Suggestions</h4>
            <ul className="suggestions-list">
              {analysisResult.suggestions.map((suggestion, idx) => (
                <li key={idx}>{suggestion}</li>
              ))}
            </ul>
          </div>
        )}

        {analysisResult.community_impact?.summary && (
          <div className="analysis-section">
            <h4>🌐 Community Impact (PoC)</h4>
            <p className="explanation-text">{analysisResult.community_impact.summary}</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default ExplanationPanel;
