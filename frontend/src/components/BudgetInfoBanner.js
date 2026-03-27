import { Info } from '@phosphor-icons/react';

const BudgetInfoBanner = ({ onDismiss }) => {
  return (
    <div className="bg-blue-50 border border-blue-200 rounded-sm p-4 mb-6">
      <div className="flex items-start gap-3">
        <Info size={20} weight="fill" className="text-[#002FA7] mt-0.5 flex-shrink-0" />
        <div className="flex-1">
          <h4 className="font-semibold text-[#0A0A0A] text-sm mb-1">About API Credits</h4>
          <p className="text-sm text-[#4B5563] leading-relaxed mb-2">
            This system uses Claude AI to generate market research reports. If you encounter a "budget exceeded" error, you have two options:
          </p>
          <ul className="text-sm text-[#4B5563] space-y-1 ml-4 mb-2">
            <li>• <strong>Add balance</strong> to your Emergent LLM key at Profile → Universal Key → Add Balance</li>
            <li>• <strong>Use your own API key</strong> by updating the EMERGENT_LLM_KEY in /app/backend/.env with your Anthropic Claude API key</li>
          </ul>
          <p className="text-xs text-[#9CA3AF]">
            See README.md for detailed instructions
          </p>
        </div>
        {onDismiss && (
          <button
            onClick={onDismiss}
            className="text-[#4B5563] hover:text-[#0A0A0A] transition-colors"
          >
            ✕
          </button>
        )}
      </div>
    </div>
  );
};

export default BudgetInfoBanner;
