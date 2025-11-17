import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { Input } from "../components/ui/input";
import { Textarea } from "../components/ui/textarea";
import { ArrowLeft, MessageCircle, Send, Inbox, User, Calendar } from "lucide-react";
import { toast } from "sonner";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "https://learning-platform-23.preview.emergentagent.com";

export default function TeacherMessages() {
  const navigate = useNavigate();
  const [teacher, setTeacher] = useState(null);
  const [messages, setMessages] = useState([]);
  const [selectedMessage, setSelectedMessage] = useState(null);
  const [replyText, setReplyText] = useState("");
  const [loading, setLoading] = useState(true);
  const [sending, setSending] = useState(false);

  useEffect(() => {
    // Get teacher info
    let teacherData = localStorage.getItem("albot_teacher");
    if (!teacherData) {
      const demoTeacher = {
        id: "demo-teacher-1",
        name: "Mësuesi Demo",
        email: "demo@teacher.al",
        school_id: "demo-school"
      };
      localStorage.setItem("albot_teacher", JSON.stringify(demoTeacher));
      teacherData = JSON.stringify(demoTeacher);
    }
    
    setTeacher(JSON.parse(teacherData));
    loadMessages(JSON.parse(teacherData));
  }, []);

  const loadMessages = async (teacherData) => {
    try {
      const response = await fetch(
        `${BACKEND_URL}/api/school/messages?user_id=${teacherData.id}&user_type=teacher`
      );
      
      if (response.ok) {
        const data = await response.json();
        // Sort by date, newest first
        const sortedMessages = data.sort((a, b) => 
          new Date(b.created_at) - new Date(a.created_at)
        );
        setMessages(sortedMessages);
      } else {
        toast.error("Gabim në ngarkimin e mesazheve");
      }
    } catch (error) {
      console.error("Error loading messages:", error);
      toast.error("Gabim në ngarkimin e mesazheve");
    }
    setLoading(false);
  };

  const handleSelectMessage = async (message) => {
    setSelectedMessage(message);
    setReplyText("");
    
    // Mark as read if unread
    if (!message.read) {
      try {
        await fetch(`${BACKEND_URL}/api/school/messages/${message.id}/read`, {
          method: "PUT"
        });
        
        // Update local state
        setMessages(messages.map(m => 
          m.id === message.id ? { ...m, read: true } : m
        ));
      } catch (error) {
        console.error("Error marking message as read:", error);
      }
    }
  };

  const handleSendReply = async () => {
    if (!replyText.trim()) {
      toast.error("Shkruani një mesazh!");
      return;
    }

    setSending(true);
    try {
      const response = await fetch(`${BACKEND_URL}/api/school/messages`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          sender_id: teacher.id,
          sender_type: "teacher",
          receiver_id: selectedMessage.sender_id,
          receiver_type: "parent",
          student_id: selectedMessage.student_id,
          subject: `RE: ${selectedMessage.subject}`,
          message: replyText
        })
      });

      if (response.ok) {
        toast.success("Mesazhi u dërgua me sukses! ✅");
        setReplyText("");
        loadMessages(teacher);
      } else {
        toast.error("Gabim në dërgimin e mesazhit");
      }
    } catch (error) {
      console.error("Error sending reply:", error);
      toast.error("Gabim në dërgimin e mesazhit");
    }
    setSending(false);
  };

  const getUnreadCount = () => {
    return messages.filter(m => !m.read).length;
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full"></div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50">
      {/* Header */}
      <div className="bg-white border-b">
        <div className="container mx-auto px-4 py-6">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <Button
                variant="ghost"
                size="icon"
                onClick={() => navigate("/teacher")}
              >
                <ArrowLeft className="w-5 h-5" />
              </Button>
              <div>
                <h1 className="text-3xl font-bold" style={{fontFamily: 'Fredoka'}}>
                  📨 Mesazhet e Mia
                </h1>
                <p className="text-gray-600 mt-1">
                  {getUnreadCount()} mesazhe të palexuara
                </p>
              </div>
            </div>
            <Button variant="outline" onClick={() => navigate("/teacher")}>
              Kthehu te Dashboard
            </Button>
          </div>
        </div>
      </div>

      <div className="container mx-auto px-4 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Messages List */}
          <div className="lg:col-span-1">
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Inbox className="w-5 h-5" />
                  Inbox ({messages.length})
                </CardTitle>
                <CardDescription>
                  Mesazhe nga prindërit
                </CardDescription>
              </CardHeader>
              <CardContent>
                {messages.length === 0 ? (
                  <div className="text-center py-8 text-gray-500">
                    <MessageCircle className="w-12 h-12 mx-auto mb-3 opacity-50" />
                    <p>Nuk ka mesazhe</p>
                  </div>
                ) : (
                  <div className="space-y-2">
                    {messages.map((message) => (
                      <div
                        key={message.id}
                        onClick={() => handleSelectMessage(message)}
                        className={`p-4 rounded-lg cursor-pointer transition-all ${
                          selectedMessage?.id === message.id
                            ? 'bg-blue-100 border-2 border-blue-500'
                            : message.read
                            ? 'bg-gray-50 hover:bg-gray-100'
                            : 'bg-blue-50 hover:bg-blue-100 border-2 border-blue-300'
                        }`}
                      >
                        <div className="flex items-start justify-between mb-2">
                          <div className="flex items-center gap-2">
                            <User className="w-4 h-4 text-gray-600" />
                            <span className={`text-sm font-semibold ${!message.read ? 'text-blue-900' : 'text-gray-900'}`}>
                              Prind
                            </span>
                          </div>
                          {!message.read && (
                            <span className="px-2 py-1 bg-blue-500 text-white text-xs rounded-full">
                              I ri
                            </span>
                          )}
                        </div>
                        <div className={`font-semibold mb-1 text-sm ${!message.read ? 'text-blue-900' : 'text-gray-700'}`}>
                          {message.subject}
                        </div>
                        <div className="text-xs text-gray-600 flex items-center gap-1">
                          <Calendar className="w-3 h-3" />
                          {new Date(message.created_at).toLocaleDateString('sq-AL')}
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </CardContent>
            </Card>
          </div>

          {/* Message Detail */}
          <div className="lg:col-span-2">
            {!selectedMessage ? (
              <Card className="h-full flex items-center justify-center">
                <CardContent className="text-center py-12">
                  <MessageCircle className="w-16 h-16 mx-auto mb-4 text-gray-300" />
                  <p className="text-gray-500 text-lg">
                    Zgjidh një mesazh për ta lexuar
                  </p>
                </CardContent>
              </Card>
            ) : (
              <Card>
                <CardHeader>
                  <CardTitle>{selectedMessage.subject}</CardTitle>
                  <CardDescription>
                    Nga: Prind • {new Date(selectedMessage.created_at).toLocaleString('sq-AL')}
                  </CardDescription>
                </CardHeader>
                <CardContent className="space-y-6">
                  {/* Original Message */}
                  <div className="p-4 bg-gray-50 rounded-lg">
                    <div className="text-gray-800 whitespace-pre-wrap">
                      {selectedMessage.message}
                    </div>
                  </div>

                  {/* Reply Section */}
                  <div className="border-t pt-6">
                    <h3 className="font-semibold mb-3 flex items-center gap-2">
                      <Send className="w-4 h-4" />
                      Përgjigju
                    </h3>
                    <Textarea
                      placeholder="Shkruani përgjigjen tuaj këtu..."
                      value={replyText}
                      onChange={(e) => setReplyText(e.target.value)}
                      rows={6}
                      className="mb-3"
                    />
                    <Button
                      onClick={handleSendReply}
                      disabled={sending || !replyText.trim()}
                      className="w-full"
                    >
                      {sending ? (
                        "Duke dërguar..."
                      ) : (
                        <>
                          <Send className="w-4 h-4 mr-2" />
                          Dërgo Përgjigjen
                        </>
                      )}
                    </Button>
                  </div>
                </CardContent>
              </Card>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
