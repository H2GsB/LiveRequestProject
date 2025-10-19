import React from 'react';

const Button = ({ children, variant, onClick, className }) => {
  const baseStyle = "px-4 py-2 rounded-lg font-semibold transition-colors duration-200";
  let style = baseStyle;

  switch (variant) {
    case 'outline':
      style += " border border-gray-300 text-gray-700 hover:bg-gray-100";
      break;
    case 'default':
    default:
      style += " bg-purple-600 text-white hover:bg-purple-700";
      break;
  }

  return (
    <button onClick={onClick} className={`${style} ${className}`}>
      {children}
    </button>
  );
};

export { Button };
