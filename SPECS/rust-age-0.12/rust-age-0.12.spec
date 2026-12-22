# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name age
%global full_version 0.12.1
%global pkgname age-0.12

Name:           rust-age-0.12
Version:        0.12.1
Release:        %autorelease
Summary:        Rust crate "age"
License:        MIT OR Apache-2.0
URL:            https://github.com/str4d/rage
#!RemoteAsset:  sha256:fd290633c2482479f70f6d1d96ae0e9f52c6a26cd5859edd47ee1fe33fc89f26
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(age-core-0.12/default) >= 0.12.0
Requires:       crate(base64-0.22/default) >= 0.22.0
Requires:       crate(bech32-0.11/default) >= 0.11.0
Requires:       crate(chacha20poly1305-0.10/alloc) >= 0.10.0
Requires:       crate(cipher-0.4/alloc) >= 0.4.3
Requires:       crate(cipher-0.4/default) >= 0.4.3
Requires:       crate(cookie-factory-0.3/default) >= 0.3.1
Requires:       crate(hkdf-0.12/default) >= 0.12.0
Requires:       crate(hmac-0.12/default) >= 0.12.0
Requires:       crate(hpke-0.12/alloc) >= 0.12.0
Requires:       crate(hpke-0.12/p256) >= 0.12.0
Requires:       crate(i18n-embed-0.16/default) >= 0.16.0
Requires:       crate(i18n-embed-0.16/fluent-system) >= 0.16.0
Requires:       crate(i18n-embed-fl-0.10/default) >= 0.10.0
Requires:       crate(lazy-static-1/default) >= 1.0.0
Requires:       crate(ml-kem-0.2/default) >= 0.2.0
Requires:       crate(ml-kem-0.2/deterministic) >= 0.2.0
Requires:       crate(nom-8/alloc) >= 8.0.0
Requires:       crate(p256-0.13/arithmetic) >= 0.13.0
Requires:       crate(pin-project-1/default) >= 1.0.0
Requires:       crate(rand-0.8/default) >= 0.8.0
Requires:       crate(rust-embed-8/default) >= 8.0.0
Requires:       crate(scrypt-0.11) >= 0.11.0
Requires:       crate(sha2-0.10/default) >= 0.10.0
Requires:       crate(sha3-0.10/default) >= 0.10.0
Requires:       crate(subtle-2/default) >= 2.6.0
Requires:       crate(x25519-dalek-2/default) >= 2.0.0
Requires:       crate(x25519-dalek-2/static-secrets) >= 2.0.0
Requires:       crate(zeroize-1/default) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/armor) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "age"

%package     -n %{name}+aes
Summary:        [BETA] A simple, secure, and modern encryption library - feature "aes"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aes-0.8/default) >= 0.8.0
Provides:       crate(%{pkgname}/aes) = %{version}

%description -n %{name}+aes
This metapackage enables feature "aes" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+aes-gcm
Summary:        [BETA] A simple, secure, and modern encryption library - feature "aes-gcm"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aes-gcm-0.10/default) >= 0.10.0
Provides:       crate(%{pkgname}/aes-gcm) = %{version}

%description -n %{name}+aes-gcm
This metapackage enables feature "aes-gcm" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+async
Summary:        [BETA] A simple, secure, and modern encryption library - feature "async"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/futures) = %{version}
Requires:       crate(%{pkgname}/memchr) = %{version}
Provides:       crate(%{pkgname}/async) = %{version}

%description -n %{name}+async
This metapackage enables feature "async" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+bcrypt-pbkdf
Summary:        [BETA] A simple, secure, and modern encryption library - feature "bcrypt-pbkdf"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(bcrypt-pbkdf-0.10/default) >= 0.10.0
Provides:       crate(%{pkgname}/bcrypt-pbkdf) = %{version}

%description -n %{name}+bcrypt-pbkdf
This metapackage enables feature "bcrypt-pbkdf" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+cbc
Summary:        [BETA] A simple, secure, and modern encryption library - feature "cbc"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(cbc-0.1/default) >= 0.1.0
Provides:       crate(%{pkgname}/cbc) = %{version}

%description -n %{name}+cbc
This metapackage enables feature "cbc" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+cli-common
Summary:        [BETA] A simple, secure, and modern encryption library - feature "cli-common"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/console) = %{version}
Requires:       crate(%{pkgname}/is-terminal) = %{version}
Requires:       crate(%{pkgname}/pinentry) = %{version}
Requires:       crate(%{pkgname}/rpassword) = %{version}
Provides:       crate(%{pkgname}/cli-common) = %{version}

%description -n %{name}+cli-common
This metapackage enables feature "cli-common" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+console
Summary:        [BETA] A simple, secure, and modern encryption library - feature "console"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(console-0.16/std) >= 0.16.0
Provides:       crate(%{pkgname}/console) = %{version}

%description -n %{name}+console
This metapackage enables feature "console" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+ctr
Summary:        [BETA] A simple, secure, and modern encryption library - feature "ctr"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(ctr-0.9/default) >= 0.9.0
Provides:       crate(%{pkgname}/ctr) = %{version}

%description -n %{name}+ctr
This metapackage enables feature "ctr" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+curve25519-dalek
Summary:        [BETA] A simple, secure, and modern encryption library - feature "curve25519-dalek"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(curve25519-dalek-4/default) >= 4.0.0
Provides:       crate(%{pkgname}/curve25519-dalek) = %{version}

%description -n %{name}+curve25519-dalek
This metapackage enables feature "curve25519-dalek" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+futures
Summary:        [BETA] A simple, secure, and modern encryption library - feature "futures"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(futures-0.3/default) >= 0.3.0
Provides:       crate(%{pkgname}/futures) = %{version}

%description -n %{name}+futures
This metapackage enables feature "futures" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+is-terminal
Summary:        [BETA] A simple, secure, and modern encryption library - feature "is-terminal"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(is-terminal-0.4/default) >= 0.4.0
Provides:       crate(%{pkgname}/is-terminal) = %{version}

%description -n %{name}+is-terminal
This metapackage enables feature "is-terminal" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+memchr
Summary:        [BETA] A simple, secure, and modern encryption library - feature "memchr"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(memchr-2/default) >= 2.5.0
Provides:       crate(%{pkgname}/memchr) = %{version}

%description -n %{name}+memchr
This metapackage enables feature "memchr" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+num-traits
Summary:        [BETA] A simple, secure, and modern encryption library - feature "num-traits"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(num-traits-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/num-traits) = %{version}

%description -n %{name}+num-traits
This metapackage enables feature "num-traits" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+pinentry
Summary:        [BETA] A simple, secure, and modern encryption library - feature "pinentry"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(pinentry-0.8/default) >= 0.8.0
Provides:       crate(%{pkgname}/pinentry) = %{version}

%description -n %{name}+pinentry
This metapackage enables feature "pinentry" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+plugin
Summary:        [BETA] A simple, secure, and modern encryption library - feature "plugin"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/which) = %{version}
Requires:       crate(%{pkgname}/wsl) = %{version}
Requires:       crate(age-core-0.12/plugin) >= 0.12.0
Provides:       crate(%{pkgname}/plugin) = %{version}

%description -n %{name}+plugin
This metapackage enables feature "plugin" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rpassword
Summary:        [BETA] A simple, secure, and modern encryption library - feature "rpassword"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rpassword-7/default) >= 7.0.0
Provides:       crate(%{pkgname}/rpassword) = %{version}

%description -n %{name}+rpassword
This metapackage enables feature "rpassword" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rsa
Summary:        [BETA] A simple, secure, and modern encryption library - feature "rsa"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rsa-0.9) >= 0.9.0
Provides:       crate(%{pkgname}/rsa) = %{version}

%description -n %{name}+rsa
This metapackage enables feature "rsa" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+ssh
Summary:        [BETA] A simple, secure, and modern encryption library - feature "ssh"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/aes) = %{version}
Requires:       crate(%{pkgname}/aes-gcm) = %{version}
Requires:       crate(%{pkgname}/bcrypt-pbkdf) = %{version}
Requires:       crate(%{pkgname}/cbc) = %{version}
Requires:       crate(%{pkgname}/ctr) = %{version}
Requires:       crate(%{pkgname}/curve25519-dalek) = %{version}
Requires:       crate(%{pkgname}/num-traits) = %{version}
Requires:       crate(%{pkgname}/rsa) = %{version}
Provides:       crate(%{pkgname}/ssh) = %{version}

%description -n %{name}+ssh
This metapackage enables feature "ssh" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+unstable
Summary:        [BETA] A simple, secure, and modern encryption library - feature "unstable"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(age-core-0.12/unstable) >= 0.12.0
Provides:       crate(%{pkgname}/unstable) = %{version}

%description -n %{name}+unstable
This metapackage enables feature "unstable" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+web-sys
Summary:        [BETA] A simple, secure, and modern encryption library - feature "web-sys"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(web-sys-0.3/default) >= 0.3.0
Requires:       crate(web-sys-0.3/performance) >= 0.3.0
Requires:       crate(web-sys-0.3/window) >= 0.3.0
Provides:       crate(%{pkgname}/web-sys) = %{version}

%description -n %{name}+web-sys
This metapackage enables feature "web-sys" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+which
Summary:        [BETA] A simple, secure, and modern encryption library - feature "which"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(which-8/default) >= 8.0.0
Provides:       crate(%{pkgname}/which) = %{version}

%description -n %{name}+which
This metapackage enables feature "which" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+wsl
Summary:        [BETA] A simple, secure, and modern encryption library - feature "wsl"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(wsl-0.1/default) >= 0.1.0
Provides:       crate(%{pkgname}/wsl) = %{version}

%description -n %{name}+wsl
This metapackage enables feature "wsl" for the Rust age crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
