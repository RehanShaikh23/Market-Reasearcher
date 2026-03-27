import { Spinner } from '@phosphor-icons/react';

const ProcessingIndicator = ({ estimatedTime, elapsedTime, stepName }) => {
  const remainingTime = Math.max(0, estimatedTime - elapsedTime);
  const progress = Math.min(100, (elapsedTime / estimatedTime) * 100);

  const formatTime = (seconds) => {
    if (seconds < 60) {
      return `${seconds}s`;
    }
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}m ${secs}s`;
  };

  return (
    <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50" data-testid="processing-indicator">
      <div className="bg-white rounded-sm p-6 md:p-8 max-w-md w-full mx-4 border border-gray-200">
        <div className="flex items-center justify-center mb-4">
          <div className="animate-spin">
            <Spinner size={32} weight="bold" className="text-[#002FA7]" />
          </div>
        </div>
        
        <h3 className="text-xl font-semibold text-[#0A0A0A] text-center mb-2">
          Processing {stepName}
        </h3>
        
        <p className="text-sm text-[#4B5563] text-center mb-4">
          AI is analyzing your market data and generating insights...
        </p>
        
        <div className="space-y-3">
          {/* Progress Bar */}
          <div className="relative h-2 bg-gray-200 rounded-sm overflow-hidden">
            <div 
              className="absolute top-0 left-0 h-full bg-[#002FA7] transition-all duration-1000"
              style={{ width: `${progress}%` }}
            />
          </div>
          
          {/* Time Information */}
          <div className="flex justify-between items-center text-xs font-mono">
            <div className="text-[#4B5563]">
              <span className="uppercase tracking-wider">Elapsed:</span>
              <span className="ml-2 font-semibold text-[#0A0A0A]">{formatTime(elapsedTime)}</span>
            </div>
            <div className="text-[#4B5563]">
              <span className="uppercase tracking-wider">
                {remainingTime > 0 ? 'Remaining:' : 'Completing:'}
              </span>
              <span className="ml-2 font-semibold text-[#002FA7]">
                {remainingTime > 0 ? `~${formatTime(remainingTime)}` : '...'}
              </span>
            </div>
          </div>
          
          {/* Estimated Total Time */}
          <div className="text-center pt-2 border-t border-gray-200">
            <span className="text-xs text-[#9CA3AF] uppercase tracking-wider">
              Estimated Total: {formatTime(estimatedTime)}
            </span>
          </div>
        </div>
        
        <p className="text-xs text-[#9CA3AF] text-center mt-4">
          Please do not close this window
        </p>
      </div>
    </div>
  );
};

export default ProcessingIndicator;
