import React, { useEffect, useState, useRef } from 'react';
import MonacoEditor from '@monaco-editor/react';

interface EditorProps {
    filePath: string;
}

export function Editor({ filePath }: EditorProps) {
    const [content, setContent] = useState<string>("");
    const [language, setLanguage] = useState<string>("plaintext");

    useEffect(() => {
        // Determine language from extension
        const ext = filePath.split('.').pop();
        switch (ext) {
            case 'py': setLanguage('python'); break;
            case 'js': setLanguage('javascript'); break;
            case 'ts': setLanguage('typescript'); break;
            case 'tsx': setLanguage('typescript'); break;
            case 'html': setLanguage('html'); break;
            case 'css': setLanguage('css'); break;
            case 'json': setLanguage('json'); break;
            case 'md': setLanguage('markdown'); break;
            default: setLanguage('plaintext');
        }

        // Fetch content
        fetch(`http://localhost:8000/api/files/read?path=${encodeURIComponent(filePath)}`)
            .then(res => res.json())
            .then(data => setContent(data.content))
            .catch(err => console.error("Failed to load file", err));
    }, [filePath]);

    const handleEditorChange = (value: string | undefined) => {
        if (value === undefined) return;

        // Simple save on every change for MVP (should be debounced or explicit save)
        // For now, let's just log it. Real save would go here.
        // fetch('http://localhost:8000/api/files/save', { ... })
    };

    return (
        <MonacoEditor
            height="100%"
            language={language}
            value={content}
            theme="vs-dark"
            onChange={handleEditorChange}
            options={{
                minimap: { enabled: false },
                fontSize: 14,
                scrollBeyondLastLine: false,
                automaticLayout: true,
            }}
        />
    );
}
