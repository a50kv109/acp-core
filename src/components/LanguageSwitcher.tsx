import React from 'react';
import { useTranslation } from 'react-i18next';

export default function LanguageSwitcher() {
  const { i18n } = useTranslation();

  const toggleLanguage = () => {
    i18n.changeLanguage(i18n.language === 'en' ? 'ru' : 'en');
  };

  return (
    <button
      onClick={toggleLanguage}
      className="text-xs border border-[#30363d] rounded-full px-3 py-1 hover:bg-[#30363d] cursor-pointer transition-colors text-[#8b949e] font-semibold"
    >
      {i18n.language === 'en' ? 'RU' : 'EN'}
    </button>
  );
}
