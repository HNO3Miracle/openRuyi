# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name cap-fs-ext
%global full_version 3.4.6
%global pkgname cap-fs-ext-3

Name:           rust-cap-fs-ext-3
Version:        3.4.6
Release:        %autorelease
Summary:        Rust crate "cap-fs-ext"
License:        Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT
URL:            https://github.com/bytecodealliance/cap-std
#!RemoteAsset:  sha256:476f0d0003a760918ed4b1e039a59e11769030416f79c8222551d22785f7f70d
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(cap-primitives-3/default) >= 3.4.6
Requires:       crate(io-lifetimes-2) >= 2.0.0
Requires:       crate(windows-sys-0.52/default) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-storage-filesystem) >= 0.52.0

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "cap-fs-ext"

%package     -n %{name}+arf-strings
Summary:        Extension traits for `Dir`, `File`, etc - feature "arf_strings"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/fs-utf8) = %{version}
Requires:       crate(arf-strings-0.7/default) >= 0.7.0
Requires:       crate(cap-std-3/arf-strings) >= 3.4.6
Provides:       crate(%{pkgname}/arf-strings) = %{version}

%description -n %{name}+arf-strings
This metapackage enables feature "arf_strings" for the Rust cap-fs-ext crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+async-trait
Summary:        Extension traits for `Dir`, `File`, etc - feature "async-trait"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(async-trait-0.1/default) >= 0.1.42
Provides:       crate(%{pkgname}/async-trait) = %{version}

%description -n %{name}+async-trait
This metapackage enables feature "async-trait" for the Rust cap-fs-ext crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+async-std
Summary:        Extension traits for `Dir`, `File`, etc - feature "async_std"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/async-trait) = %{version}
Requires:       crate(%{pkgname}/cap-async-std) = %{version}
Requires:       crate(async-std-1/attributes) >= 1.13.0
Requires:       crate(async-std-1/default) >= 1.13.0
Requires:       crate(async-std-1/io-safety) >= 1.13.0
Requires:       crate(io-lifetimes-2/async-std) >= 2.0.0
Provides:       crate(%{pkgname}/async-std) = %{version}

%description -n %{name}+async-std
This metapackage enables feature "async_std" for the Rust cap-fs-ext crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+async-std-arf-strings
Summary:        Extension traits for `Dir`, `File`, etc - feature "async_std_arf_strings"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/arf-strings) = %{version}
Requires:       crate(%{pkgname}/async-std-fs-utf8) = %{version}
Requires:       crate(cap-async-std-3/arf-strings) >= 3.4.6
Provides:       crate(%{pkgname}/async-std-arf-strings) = %{version}

%description -n %{name}+async-std-arf-strings
This metapackage enables feature "async_std_arf_strings" for the Rust cap-fs-ext crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+async-std-fs-utf8
Summary:        Extension traits for `Dir`, `File`, etc - feature "async_std_fs_utf8"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/camino) = %{version}
Requires:       crate(cap-async-std-3/fs-utf8) >= 3.4.6
Provides:       crate(%{pkgname}/async-std-fs-utf8) = %{version}

%description -n %{name}+async-std-fs-utf8
This metapackage enables feature "async_std_fs_utf8" for the Rust cap-fs-ext crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+camino
Summary:        Extension traits for `Dir`, `File`, etc - feature "camino"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(camino-1/default) >= 1.0.5
Provides:       crate(%{pkgname}/camino) = %{version}

%description -n %{name}+camino
This metapackage enables feature "camino" for the Rust cap-fs-ext crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+cap-async-std
Summary:        Extension traits for `Dir`, `File`, etc - feature "cap-async-std"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(cap-async-std-3/default) >= 3.4.6
Provides:       crate(%{pkgname}/cap-async-std) = %{version}

%description -n %{name}+cap-async-std
This metapackage enables feature "cap-async-std" for the Rust cap-fs-ext crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+cap-std
Summary:        Extension traits for `Dir`, `File`, etc - feature "cap-std" and 2 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(cap-std-3/default) >= 3.4.6
Provides:       crate(%{pkgname}/cap-std) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+cap-std
This metapackage enables feature "cap-std" for the Rust cap-fs-ext crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default", and "std" features.

%package     -n %{name}+fs-utf8
Summary:        Extension traits for `Dir`, `File`, etc - feature "fs_utf8"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/camino) = %{version}
Requires:       crate(cap-std-3/fs-utf8) >= 3.4.6
Provides:       crate(%{pkgname}/fs-utf8) = %{version}

%description -n %{name}+fs-utf8
This metapackage enables feature "fs_utf8" for the Rust cap-fs-ext crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
