# The project stores the original vector figure plates as portable PDF data.
# Rebuild them before typesetting. No external commands or services are required.
use MIME::Base64 qw(decode_base64);
for my $name ('figures', 'followup') {
    my $source = "$name.txt";
    next unless -f $source;
    open(my $in, '<', $source) or die "Cannot open $source: $!";
    my $encoded = do { local $/; <$in> };
    close($in);
    my $pdf = decode_base64($encoded);
    die "Invalid figure data in $source" unless $pdf =~ /^%PDF-/ && $pdf =~ /%%EOF\s*$/s;
    open(my $out, '>:raw', "$name.pdf") or die "Cannot write $name.pdf: $!";
    print {$out} $pdf;
    close($out) or die "Cannot finish $name.pdf: $!";
}
