import React, { useState } from 'react';
import { Editor } from './components/Editor';
import { FileTree } from './components/FileTree';
import { Terminal } from './components/Terminal';
import { Chat } from './components/Chat';
import { Panel, PanelGroup, PanelResizeHandle } from 'react-resizable-panels'; // We'll need to add this dep or just use flexbox for now
import { Folder, Terminal as TerminalIcon, MessageSquare } from 'lucide-react';

// Simple flex layout for MVP since we can't easily add more deps without npm
function App() {
    const [activeFile, setActiveFile] = useState<string | null>(null);

    return (
        <div className="h-screen w-screen flex flex-col bg-gray-900 text-white overflow-hidden">
            {/* Header */}
            <div className="h-12 border-b border-gray-800 flex items-center px-4 bg-gray-950">
                <span className="font-bold text-lg bg-gradient-to-r from-purple-400 to-blue-400 bg-clip-text text-transparent">
                    OpenGravity IDE
                </span>
            </div>

            {/* Main Content */}
            <div className="flex-1 flex overflow-hidden">
                {/* Sidebar */}
                <div className="w-64 border-r border-gray-800 flex flex-col bg-gray-950">
                    <div className="p-2 text-xs font-semibold text-gray-400 uppercase tracking-wider flex items-center gap-2">
                        <Folder size={14} /> Explorer
                    </div>
                    <div className="flex-1 overflow-auto">
                        <FileTree onSelect={setActiveFile} />
                    </div>
                </div>

                {/* Editor & Terminal Area */}
                <div className="flex-1 flex flex-col min-w-0">
                    <div className="flex-1 relative">
                        {activeFile ? (
                            <Editor filePath={activeFile} />
                        ) : (
                            <div className="h-full flex items-center justify-center text-gray-500">
                                Select a file to edit
                            </div>
                        )}
                    </div>

                    {/* Terminal Panel */}
                    <div className="h-48 border-t border-gray-800 bg-black flex flex-col">
                        <div className="h-8 border-b border-gray-800 flex items-center px-4 bg-gray-900 text-xs text-gray-400 gap-2">
                            <TerminalIcon size={14} /> Terminal
                        </div>
                        <div className="flex-1 p-2 overflow-hidden">
                            <Terminal />
                        </div>
                    </div>
                </div>

                {/* Chat Sidebar */}
                <div className="w-80 border-l border-gray-800 flex flex-col bg-gray-950">
                    <div className="p-2 text-xs font-semibold text-gray-400 uppercase tracking-wider flex items-center gap-2 border-b border-gray-800">
                        <MessageSquare size={14} /> AI Assistant
                    </div>
                    <div className="flex-1 overflow-hidden">
                        <Chat />
                    </div>
                </div>
            </div>
        </div>
    );
}

export default App;
