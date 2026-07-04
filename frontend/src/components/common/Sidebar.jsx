import React from 'react';
import Link from 'next/link';
import { Button } from '@/components/ui/button';
import {
  Home,
  FileText,
  Microscope,
  Activity,
  BarChart3,
  Settings
} from 'lucide-react';

export default function Sidebar({ isOpen, onClose }) {
  const navItems = [
    { icon: Home, label: 'Dashboard', href: '/dashboard' },
    { icon: FileText, label: 'Resume', href: '/resume' },
    { icon: Microscope, label: 'Interview', href: '/interview' },
    { icon: Activity, label: 'Feedback', href: '/feedback' },
    { icon: BarChart3, label: 'Recommendations', href: '/recommendations' },
    { icon: Settings, label: 'Settings', href: '/settings' },
  ];

  if (!isOpen) {
    return (
      <div className="flex flex-col items-center p-4 bg-gray-800 border-r border-gray-700 min-h-screen w-16">
        {navItems.map((item, index) => (
          <Link href={item.href} key={index} className="w-full p-3 text-center text-gray-400 hover:text-white hover:bg-gray-700 rounded-lg transition">
            <item.icon className="w-6 h-6" />
          </Link>
        ))}
      </div>
    );
  }

  return (
    <div className="flex flex-col justify-between p-4 bg-gray-800 border-r border-gray-700 min-h-screen w-64">
      <div className="space-y-2">
        {navItems.map((item, index) => (
          <Link href={item.href} key={index} className="flex items-center space-x-3 p-3 text-gray-400 hover:text-white hover:bg-gray-700 rounded-lg transition">
            <item.icon className="w-6 h-6" />
            <span>{item.label}</span>
          </Link>
        ))}
      </div>

      <div className="mt-8">
        <Button variant="ghost" className="w-full justify-start text-gray-400 hover:text-white hover:bg-gray-700">
          <span className="text-xs text-gray-500">v2.1.0</span>
        </Button>
      </div>
    </div>
  );
}